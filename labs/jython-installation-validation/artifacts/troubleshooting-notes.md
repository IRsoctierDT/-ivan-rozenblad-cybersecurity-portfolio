# Jython Installation & Validation — Troubleshooting Notes

**Author:** Ivan Rozenblad
**Type:** Tooling lab — troubleshooting log
**Environments (validated runs):** Ubuntu 24.04.5 LTS (x86_64) with OpenJDK 21.0.13.1; macOS 27.3 (arm64) with Homebrew OpenJDK 27.0.1.1
**Parent lab:** [`../README.md`](../README.md)

These are the install/launch failure modes for **Jython 2.7.4**, with the symptom, root
cause, and resolution for each. Jython 2.7.4 requires **Java 8 as the minimum**; several
issues below trace back to the Java runtime on `PATH`.

The **Basis** column states how far I can vouch for each row: **Reproduced** means I
triggered it during this lab; **Verified** means I checked the underlying fact against the
installer or its shipped files without triggering the failure; **Documented** means it comes
from upstream or general Java behaviour and I have not tested it.

---

## Issue Log

| # | Symptom | Cause | Resolution | Basis |
|---|---|---|---|---|
| 1 | `jython: command not found` | The installer places the `jython` launcher in the install's `bin` directory; it is **not** added to `PATH` automatically. | Invoke the launcher by full path, or add the install `bin` dir to `PATH`, e.g. `export PATH=/opt/jython/bin:$PATH`. On Windows the launcher is `bin\jython.exe`. | Reproduced (Linux). Windows launcher name verified from the installer JAR's contents, not run. |
| 2 | `Error: Unable to access jarfile <name>.jar` | `java -jar` was pointed at a wrong path/filename, or the JAR is in a different directory. | `cd` to the download directory and pass the exact filename (e.g. `jython-installer-2.7.4.jar`); verify with a directory listing first. Do **not** retry with `sudo`: it fails the same way, because the cause is the path, not permissions. | Reproduced (macOS): ran the installer from `~` instead of the download directory; `sudo` retry failed identically. |
| 3 | `java.lang.UnsupportedClassVersionError` | The JVM is **older** than the class files require. Jython 2.7.4's classes are bytecode major version `52` (Java 8), so this appears when `java` on `PATH` is older than Java 8. | Point `JAVA_HOME`/`PATH` at a Java 8+ runtime. Major-version map: `52` = Java 8, `55` = Java 11, `65` = Java 21. | Verified (class-file version read from `jython.jar`); failure itself not triggered. |
| 4 | `NoClassDefFoundError` launching the installer JAR (`Unable to initialize main class org.python.util.install.Installation … InstallationCancelledException`) | **Root cause not confirmed upstream.** Reported against the 2.7.2 installer in [jython/jython#191](https://github.com/jython/jython/issues/191), opened June 2022 and still open as of 2026-12-26. A truncated download is a plausible cause but is my inference, not a finding in that issue. | Check the JAR against the SHA-1 published on Maven Central, re-download if it differs, and confirm which `java` is being invoked (`which java`, `java -version`). | Documented (upstream issue); not reproduced with 2.7.4 on OpenJDK 21. |
| 5 | Launcher can't find a JVM | `JAVA_HOME` / `PATH` not set correctly — the `bin/jython` launcher relies on a Java runtime being resolvable. | Linux/macOS: `export JAVA_HOME=/path/to/jdk` and `export PATH=$JAVA_HOME/bin:$PATH`. Windows: `set JAVA_HOME=…` and update `PATH`. The 2.7.4 installer has no option to pin a runtime into the launcher. | Verified (installer `--help` lists no such option); failure not triggered. |
| 6 | Installer started with no flags on a headless host crashes with `java.lang.NullPointerException … ConsoleInstaller.question` | With no display the installer falls back to the **console** installer, which then prompts for input. With no interactive stdin (CI job, non-interactive SSH command) it reads nothing and crashes at the first prompt. | Run interactively with `--console` (`-c`), or use an unattended silent install: `java -jar jython-installer-2.7.4.jar -s -d /path/to/dir -t standard` — silent mode **requires** `-d`. | Reproduced. |
| 7 | `-t standalone` install fails: `InstallerException: Error accessing jar file`, caused by `java.util.zip.ZipException: duplicate entry: META-INF/LICENSE.txt`; the resulting `jython.jar` is reported as `Invalid or corrupt jarfile` | The installer's standalone packager writes a duplicate entry while repacking the JAR. | Use the published `jython-standalone-2.7.4.jar` from Maven Central instead; it ran the test script correctly. | Reproduced (OpenJDK 21). Not tested on other Java versions. |
| 8 | `WARNING: A restricted method in java.lang.System has been called … java.lang.System::load has been called by com.kenai.jffi.internal.StubLoader` on every start; `WARNING: A terminally deprecated method in sun.misc.Unsafe has been called … org.python.netty.util.internal.PlatformDependent0$3` during the installer's pip step | Libraries bundled in `jython.jar` (jffi, shaded Netty) use JVM features that newer JDKs restrict or are removing. Seen on OpenJDK 27; not seen on OpenJDK 21. | Harmless today — all checks passed. To silence the native-access warning, pass the JVM option through the launcher: `jython -J--enable-native-access=ALL-UNNAMED`. For a quiet, long-lived setup, run Jython on an LTS JDK such as 21. | Reproduced (macOS, OpenJDK 27). With `-J--enable-native-access=ALL-UNNAMED` the native-access warning no longer appears on OpenJDK 27. |
| 9 | Non-ASCII output garbled / `UnicodeEncodeError` on the Windows console | The Windows console's default OEM/ANSI code page mangles non-ASCII output. | `chcp 65001` switches the console to UTF-8 for output; command-line arguments and filenames may still be affected. | Documented; **not tested** — no Windows host in this lab. |

---

## Environment

Values recorded from the host used for the validated run (2026-12-26 UTC):

- **OS:** Ubuntu 24.04.5 LTS, x86_64, Linux kernel 6.18 (cloud lab container)
- **JDK/JRE version** (`java -version`):

  ```
  openjdk version "21.0.13.1" 2026-11-17
  OpenJDK Runtime Environment (build 21.0.13.1+2-1-24.04.1-Ubuntu)
  OpenJDK 64-Bit Server VM (build 21.0.13.1+2-1-24.04.1-Ubuntu, mixed mode, sharing)
  ```

- **Jython version** (`jython --version`, printed to stderr):

  ```
  Jython 2.7.4
  ```

- **Install method:** `java -jar jython-installer-2.7.4.jar -s -d /opt/jython -t standard`
- **Installer SHA-1:** `c1c0f7fbaa3e47d1207b67d986689c4510da26ac` (matches Maven Central)

### macOS re-run (2026-12-26)

- **OS:** macOS 27.3 (build 26C62), `arm64`
- **JDK/JRE version** (`java -version`):

  ```
  openjdk version "27.0.1.1" 2026-11-17
  OpenJDK Runtime Environment Homebrew (build 27.0.1.1)
  OpenJDK 64-Bit Server VM Homebrew (build 27.0.1.1, mixed mode, sharing)
  ```

- **Jython version:** `Jython 2.7.4` (stderr; stdout empty)
- **Install method:** `java -jar jython-installer-2.7.4.jar -s -d "$HOME/jython2.7.4" -t standard` (no `sudo`)
- **Artifact integrity:** `shasum -a 256 -c` reported `OK` for both the installer and standalone JARs

---

## Validation Checklist

Checked items were observed in the Linux run recorded in
[`./validation-transcript.txt`](./validation-transcript.txt) and again in the macOS re-run.

- [x] `java -version` reports a Java 8+ runtime resolvable on `PATH` (OpenJDK 21.0.13.1).
- [x] Jython installed from an official Maven Central artifact, checksum verified — not via `pip`/OS package manager.
- [x] `jython --version` prints `Jython 2.7.4` (to stderr).
- [x] REPL startup banner names both the Jython version and the underlying JVM (`… on java21.0.13.1`).
- [x] `import sys; print(sys.version)` returns the version, and `sys.platform` reads as a `java…` value.
- [x] Java interop smoke test (`from java.lang import System; System.out.println("Hola")`) prints without a traceback.
- [x] A trivial `.py` script runs end-to-end via `jython test.py` and via the standalone JAR.
- [x] Run repeated on macOS (all five checks passed; see the parent README's macOS re-run section).

---

*Lab performed in a controlled environment for educational and portfolio purposes.*
