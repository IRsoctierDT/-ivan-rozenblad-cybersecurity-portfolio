# Jython Installation & Validation

**Author:** Ivan Rozenblad
**Type:** Tooling lab — installation & environment validation
**Environments (validated runs):** Ubuntu 24.04.5 LTS (x86_64) cloud lab container with OpenJDK 21.0.13.1; macOS 27.3 (arm64) with Homebrew OpenJDK 27.0.1.1
**Status:** ✅ Validated on Linux and macOS, 2026-12-26

---

## Executive Summary

As part of building out a tooling lab, I installed and validated **Jython** — an
implementation of the Python language that runs on the Java Virtual Machine (JVM). Unlike
CPython, Jython is not fetched from PyPI or an OS package manager: it ships as JAR
artifacts from Maven Central and runs on top of a Java runtime, which makes it useful for
scripting against Java libraries and embedding a Python interpreter inside JVM
applications.

This lab documents a clean, repeatable install of the current stable release
(**Jython 2.7.4**, tagged final on 18 August 2024), followed by a layered validation pass:
confirming the interpreter version, reading the startup banner to verify which JVM it bound
to, checking the version programmatically through the `sys` module, and running a
Python-to-Java interop smoke test to prove the language bridge is live. A short
troubleshooting section captures the failure modes I accounted for; the full issue log
lives in [`./artifacts/troubleshooting-notes.md`](./artifacts/troubleshooting-notes.md).

> **Evidence scope:** the commands and outputs shown under [Validation](#validation) come
> from the Linux run, recorded in
> [`./artifacts/validation-transcript.txt`](./artifacts/validation-transcript.txt). I then
> repeated the same steps on my macOS workstation; those results and the differences are in
> [macOS re-run](#macos-re-run). Windows-specific behaviour (launcher, console encoding) is
> stated from documentation and has not been tested.

> **Note on the language version:** Jython 2.7.x implements **Python 2.7 only** — there is
> no released Python 3 (Jython 3.x) line as of 2.7.4. Python 2.7 (the language) is no longer
> supported by the Python Software Foundation, so I treat Jython here as a JVM-scripting and
> interop tool for a lab context, not as a general-purpose modern Python runtime.

---

## Objectives

- Confirm the prerequisites (a Java 8+ runtime resolvable on `PATH`) before installing.
- Install Jython 2.7.4 from an official Maven Central artifact, using a repeatable,
  non-interactive method where possible.
- Verify the installed interpreter version (`jython --version`).
- Read the REPL startup banner to confirm both the Jython version and the underlying JVM.
- Confirm the version programmatically via the `sys` module.
- Prove the Python-to-Java bridge works with a `java.lang` interop smoke test.
- Run a trivial `.py` script end-to-end as functional validation.

---

## Prerequisites

| Requirement | Detail |
|---|---|
| **Java runtime** | Jython 2.7.4 requires **Java 8 as the minimum**: its classes are compiled to bytecode major version 52 and the JAR manifest records `jdk-target-version: 1.8`. This lab ran it on OpenJDK 21. A JRE is sufficient to *run* Jython; a JDK is only needed to compile/build. |
| **`java` on `PATH`** | The launcher relies on a Java runtime being resolvable. Confirm with `java -version` before starting. |
| **Distribution artifact** | Jython is delivered as JARs from **Maven Central** (group `org.python`) — the **installer JAR** (`jython-installer-2.7.4.jar`) or the **standalone JAR** (`jython-standalone-2.7.4.jar`). It is **not** installed via `pip` or an OS package manager. |

Verify the Java runtime first:

```bash
java -version
```

If `java` is not found, or reports a version older than 8, resolve that before continuing
(see [Troubleshooting](#troubleshooting)). Per the `NEWS` file shipped with 2.7.4, the release
fixes `from java import *` on Java 21 (GH-304) and gives its JARs automatic module names for
use in modular (JPMS) builds (GH-325).

### Verify the download before running it

The installer is executable code, so I check it against the checksum Maven Central publishes
alongside each artifact (`<artifact>.jar.sha1`) before launching it:

```bash
sha1sum jython-installer-2.7.4.jar        # macOS: shasum -a 1 jython-installer-2.7.4.jar
```

| Artifact | SHA-1 (matches the value published on Maven Central) | SHA-256 (computed locally) |
|---|---|---|
| `jython-installer-2.7.4.jar` | `c1c0f7fbaa3e47d1207b67d986689c4510da26ac` | `6001f0741ed5f4a474e5c5861bcccf38dc65819e25d46a258cbc0278394a070b` |
| `jython-standalone-2.7.4.jar` | `df61c8c28ce458bc84d92a12aaaf20b15dbc55db` | `1fba1769effcc8b19f5e10436bc8274a158ce988559f257927c24c73bb137f3c` |

SHA-1 is what the repository publishes and is adequate for detecting a corrupt download; it
is not a strong defence against a deliberately substituted file. Maven Central also publishes
a detached PGP signature (`.asc`) for each artifact, which I did not verify in this run.

---

## Installation

Jython offers two delivery models. I document both; either produces a working interpreter.

### Option A — Installer JAR (installs Jython as a local application)

The installer is launched with `java -jar`. With no flags it opens a **GUI installer** on
desktop systems. On a headless host it falls back to the console installer, which I
confirmed here (no display available):

```bash
java -jar jython-installer-2.7.4.jar
```

For a headless box or an SSH session, force the text-based **console** installer:

```bash
java -jar jython-installer-2.7.4.jar --console      # short form: -c
```

For a fully unattended install, use **silent** mode. Silent mode **requires** a target
directory (`-d`); `-t` selects the install type:

```bash
java -jar jython-installer-2.7.4.jar -s -d /opt/jython -t standard
```

Installer flags:

| Flag | Meaning |
|---|---|
| `-c`, `--console` | Text-based interactive install (headless-friendly) |
| `-s`, `--silent` | Non-interactive install (**requires** `-d`) |
| `-d`, `--directory <dir>` | Target install directory |
| `-t`, `--type <type>` | `standard` (core, mod, demo, doc, ensurepip — the default), `minimum` (core only), `all` (everything incl. src), or `standalone` (single executable `jython.jar`) |
| `-i`, `--include <parts>` / `-e`, `--exclude <parts>` | Fine-grained control over `mod`, `demo`, `doc`, `src`, `ensurepip` (excludes override includes) |
| `-v`, `--verbose` | More output during installation |
| `-h`, `--help`, `-?` | List all options |

This table is taken from the installer's own `--help` output for 2.7.4. That release has **no**
option for pinning a specific Java runtime into the launcher; the launcher finds Java through
`JAVA_HOME` or `PATH`.

> **Observed defect:** on OpenJDK 21 the `-t standalone` install type failed for me with
> `java.util.zip.ZipException: duplicate entry: META-INF/LICENSE.txt` and left an unusable
> `jython.jar`. For a single-file Jython I use the published standalone JAR (Option B) instead.

As its final step, the `standard` install provisions **pip** and **setuptools** (this run
installed pip 19.1 and setuptools 41.0.1) — this is for installing Python packages *into*
Jython, not for installing Jython itself. Those versions are years old and Python 2.7-only,
so I treat the bundled pip as lab-only tooling. After install, the interpreter is launched
via the launcher in the install's `bin` directory: `bin/jython` (a shell script) on Unix-like
systems. The installer JAR also carries a native `bin/jython.exe` for Windows, which I have
not run.

### Option B — Standalone JAR (no install step)

The standalone JAR runs Jython directly, with no install. It embeds the Python standard
library and can also sit on a Java application's classpath to embed Jython:

```bash
# Interactive interpreter
java -jar jython-standalone-2.7.4.jar

# Run a script
java -jar jython-standalone-2.7.4.jar script.py
```

> **Which to choose:** I used the installer JAR when I wanted a persistent install with a
> `bin/jython` launcher and bundled pip; I used the standalone JAR for quick, disposable
> runs and for classpath embedding. Both ran the same test script with identical output in
> this lab.

### A note on the runtime "registry"

At startup Jython locates its root directory from the Java system property `python.home`,
falling back to `install.root`, and finally to locating `jython.jar` on the classpath. It
then reads `rootdir/registry` (a file of `prop=value` pairs), sets `sys.prefix` /
`sys.exec_prefix` to that root, and appends `rootdir/Lib` to `sys.path`. A per-user
overrides file of the same form is read from `user.home/.jython`. Properties are commonly
set on the Java command line with `-D`, e.g. `-Dpython.home=...` or `-Dpython.path=...`.

---

## Validation

I validated the install in layers, from a simple version check up to a live Python-to-Java
call. If the standalone JAR was used instead of the installer, substitute
`java -jar jython-standalone-2.7.4.jar` for the `jython` launcher in each step.

### 1. Interpreter version

```bash
jython --version
```

Actual output:

```
Jython 2.7.4
```

Like CPython 2.7, Jython writes this string to **stderr**, not stdout. I confirmed it by
discarding stderr and counting what was left on stdout — zero bytes:

```bash
jython --version 2>/dev/null | wc -c      # prints 0
```

This matters in scripts: `VERSION=$(jython --version)` captures nothing unless stderr is
redirected (`2>&1`).

### 2. REPL startup banner

Launching the interpreter with no arguments starts the console. The banner names both the
Jython version and the JVM actually running it — a fast confirmation the Java bridge
initialized:

```bash
jython
```

Actual banner from this run (the bracketed VM name and trailing `on java…` reflect the JRE
in use, so they will differ on another host):

```pycon
Jython 2.7.4 (tags/v2.7.4:3f256f4a7, Aug 18 2024, 10:30:53)
[OpenJDK 64-Bit Server VM (Ubuntu)] on java21.0.13.1
Type "help", "copyright", "credits" or "license" for more information.
>>>
```

### 3. Version via the `sys` module (scriptable equivalent)

The same version string is available programmatically, and `sys.platform` returns a
`java`-prefixed value:

```pycon
>>> import sys
>>> print(sys.version)
2.7.4 (tags/v2.7.4:3f256f4a7, Aug 18 2024, 10:30:53)
[OpenJDK 64-Bit Server VM (Ubuntu)]
>>> sys.platform
PyShadowString('java21.0.13.1', 'linux2')
```

`sys.platform` is not a plain string in Jython 2.7: it is a `PyShadowString` that reads as
`java<version>` but also compares equal to the host platform name (`linux2` here), so that
CPython-oriented code checking `sys.platform` still behaves sensibly.

The standard-library `platform` module is also present in Jython's `Lib`;
`platform.java_ver()` reports the JVM version, vendor, and OS.

### 4. Python-to-Java interop smoke test

Importing a `java.lang` class and calling a Java method proves the Python-to-Java bridge is
live. If this runs without a traceback and prints the string, the classpath and interop
layer are healthy:

```pycon
>>> from java.lang import System
>>> System.out.println("Hola")
Hola
```

To inspect the live JVM configuration, read Java system properties directly:

```pycon
>>> System.getProperty("java.version")
u'21.0.13.1'
```

### 5. Run a script end-to-end

Finally, functional validation with a trivial script (`test.py`):

```python
from java.lang import System

System.out.println("Hello from Jython")
print("ok")
```

```bash
jython test.py
# or, with the standalone JAR:
java -jar jython-standalone-2.7.4.jar test.py
```

Actual output — identical from the installed launcher and from the standalone JAR:

```
Hello from Jython
ok
```

### Validation results

| # | Check | Command | Observed result | Status |
|---|---|---|---|---|
| 1 | Interpreter version | `jython --version` | `Jython 2.7.4` on stderr; stdout empty | ✅ Pass |
| 2 | Startup banner | `jython` | Banner names Jython 2.7.4 and `OpenJDK 64-Bit Server VM … on java21.0.13.1` | ✅ Pass |
| 3 | Version via `sys` | `import sys; print(sys.version)` | `2.7.4 (tags/v2.7.4:3f256f4a7, …)`; `sys.platform` reads `java21.0.13.1` | ✅ Pass |
| 4 | Java interop | `from java.lang import System; System.out.println("Hola")` | Prints `Hola`, no traceback | ✅ Pass |
| 5 | Script execution | `jython test.py` and `java -jar jython-standalone-2.7.4.jar test.py` | `Hello from Jython` / `ok` from both | ✅ Pass |

Full transcript: [`./artifacts/validation-transcript.txt`](./artifacts/validation-transcript.txt).

---

## macOS re-run

I repeated the lab on my workstation with the install directed at `$HOME/jython2.7.4`, so it
needed no elevated privileges.

| Item | Result on macOS |
|---|---|
| Host | macOS 27.3 (build 26C62), `arm64` |
| Java | `openjdk version "27.0.1.1" 2026-11-17`, OpenJDK 64-Bit Server VM Homebrew |
| Artifact integrity | SHA-256 of both JARs matched the values in [Prerequisites](#prerequisites) (`shasum -a 256 -c`: both `OK`) |
| Silent install | Completed; pip 19.1 and setuptools 41.0.1 provisioned |
| 1. `jython --version` | `Jython 2.7.4`; stdout empty (`wc -c` printed `0`), so the stderr behaviour is the same |
| 2. Banner | `Jython 2.7.4 (tags/v2.7.4:3f256f4a7, Aug 18 2024, 10:30:53)` / `[OpenJDK 64-Bit Server VM (Homebrew)] on java27.0.1.1` |
| 3. `sys` module | Same `sys.version`; `sys.platform` is `PyShadowString('java27.0.1.1', 'darwin')` |
| 4. Java interop | `Hola` printed; `System.getProperty("java.version")` returned `u'27.0.1.1'` |
| 5. Script | `Hello from Jython` / `ok` from both the launcher and the standalone JAR |

All five checks passed. Two things differed from the Linux run:

**1. Java 27 prints warnings that Java 21 did not.** Each interpreter start emits:

```
WARNING: A restricted method in java.lang.System has been called
WARNING: java.lang.System::load has been called by com.kenai.jffi.internal.StubLoader in an unnamed module (…/jython.jar)
WARNING: Use --enable-native-access=ALL-UNNAMED to avoid a warning for callers in this module
WARNING: Restricted methods will be blocked in a future release unless native access is enabled
```

and the installer's pip step additionally emits:

```
WARNING: A terminally deprecated method in sun.misc.Unsafe has been called
WARNING: sun.misc.Unsafe::objectFieldOffset has been called by org.python.netty.util.internal.PlatformDependent0$3 (…/jython.jar)
WARNING: sun.misc.Unsafe::objectFieldOffset will be removed in a future release
```

Both come from libraries bundled inside Jython 2.7.4 (jffi and a shaded Netty), not from my
code, and nothing failed. They are a forward-compatibility signal: the JVM states that a
future release will block the first by default and remove the second, at which point this
Jython release may stop working on the newest JDKs without extra flags. The launcher passes
JVM options through with a `-J` prefix, so the documented remedy for the first warning is
`jython -J--enable-native-access=ALL-UNNAMED`. I confirmed on this Mac that with that option
the four native-access warning lines no longer appear on Java 27.

**2. I reproduced the `Unable to access jarfile` error.** I ran the installer after changing
back to my home directory, so the relative filename no longer resolved. My first reaction
was to retry with `sudo`, which failed identically — the problem was the path, not
permissions. Returning to the download directory fixed it. The lesson I am keeping: read the
error before escalating privilege; `sudo` was never the right tool for a file-not-found.

### macOS screenshots

These are direct captures of the Terminal window from that session. The star and arrow
marks are my own annotations pointing at the lines of interest. The machine hostname in the
window title is redacted.

**`java -version`, checksum verification, the `Unable to access jarfile` error, and the silent install**

![macOS: java -version, checksum check, jarfile path error and silent install](./screenshots/macos-install.jpg)

**`jython --version` on stderr (stdout byte count `0`) and the REPL starting on Java 27**

![macOS: jython --version, empty stdout, and REPL startup with JVM warnings](./screenshots/macos-version-stderr.jpg)

**REPL banner, `sys.version`, `sys.platform`, and the `java.lang.System` interop test**

![macOS: REPL banner, sys module checks and Java interop](./screenshots/macos-repl-interop.jpg)

**Script run via the launcher and the standalone JAR, `sw_vers`, and the native-access flag silencing the warning**

![macOS: test.py runs, sw_vers output, and a warning-free run with --enable-native-access](./screenshots/macos-script-run.jpg)

---

## Troubleshooting

Common install/launch failures and their fixes are documented separately in
[`./artifacts/troubleshooting-notes.md`](./artifacts/troubleshooting-notes.md). In brief:

- **`jython: command not found`** — the install `bin` directory is not on `PATH`; invoke by
  full path or add it (`export PATH=/opt/jython/bin:$PATH`).
- **`Error: Unable to access jarfile …`** — wrong path or filename; `cd` to the download
  directory and pass the exact filename.
- **`java.lang.UnsupportedClassVersionError`** — the `java` on `PATH` is older than the
  Java 8 minimum; point `JAVA_HOME`/`PATH` at a new-enough runtime.
- **`NoClassDefFoundError` launching the installer** — reported upstream in
  [jython/jython#191](https://github.com/jython/jython/issues/191) (open, no confirmed root
  cause); verify the JAR checksum and the `java` being invoked.
- **Installer crashes with `NullPointerException` when headless and non-interactive** — the
  console fallback has no input to read; use silent mode (`-s -d <dir>`).
- **`-t standalone` fails with `duplicate entry: META-INF/LICENSE.txt`** (seen on OpenJDK 21)
  — use the published standalone JAR.
- **Windows console encoding** — not tested in this lab; see the notes file.

---

## Screenshots

Evidence is stored in [`screenshots/`](./screenshots/). These images are rendered from the
recorded terminal session in
[`./artifacts/validation-transcript.txt`](./artifacts/validation-transcript.txt), not
photographs of a desktop window; the text in them is the unmodified command output.

**Java runtime, artifact checksum, silent install, and `jython --version`**

![java -version output, installer checksum, silent install and jython --version](./screenshots/java-version.png)

**REPL startup banner, `sys.version`, and the `java.lang.System` interop smoke test**

![Jython REPL startup banner, sys.version and Java interop](./screenshots/jython-startup.png)

**Script execution through the installed launcher and the standalone JAR**

![test.py run through the jython launcher and the standalone JAR](./screenshots/validation-tests.png)

---|---|
| `java-version.png` | Output of `java -version`, confirming a Java 8+ runtime on `PATH` |
| `jython-startup.png` | The Jython REPL startup banner naming both the Jython and JVM versions |
| `validation-tests.png` | The `sys.version` check and the `java.lang.System` interop smoke test |

> The PNGs are to be dropped into `./screenshots/`, and this placeholder note replaced with
> the embedded images once captured.

---

*Lab performed in a controlled environment for educational and portfolio purposes.*
