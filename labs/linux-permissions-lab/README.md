# Linux Permissions Lab — Applying Least Privilege with `chmod`

**Author:** Ivan Rozenblad
**Type:** Linux file-permissions lab
**Environment (validated run):** Ubuntu 24.04.5 LTS (x86_64) cloud lab container; Bash; GNU coreutils 9.4
**Working directory:** `/home/researcher2/projects`
**Status:** ✅ Validated — every permission change tested from three accounts, 2026-12-26

---

## Executive Summary

As a security professional supporting a research team, I audited and corrected file and
directory permissions in a shared `projects` directory. Several files granted more access
than the team's policy allowed: a world-writable file, a private file readable by the
group, a hidden file the group could write to but not read, and a `drafts` directory other
team members could enter. I used `ls -la` to inspect the permission strings and `chmod` to
bring each item in line with the principle of **least privilege**.

I did not stop at reading mode strings. For each item I attempted the unauthorized access
from a second account before the change and again after it, so the result is demonstrated
rather than assumed. That testing caught a real mistake in my first remediation of the
`drafts` directory, described in [Finding](#finding-removing-x-alone-does-not-hide-a-directory).

> **Evidence scope:** the scenario (paths, filenames, the `researcher2` account and
> `research_team` group) comes from a training exercise. I recreated it on the host named
> above with real accounts and ran every command shown. The full session is in
> [`./artifacts/validation-transcript.txt`](./artifacts/validation-transcript.txt).

---

## Objectives

- Read and interpret Linux permission strings.
- Identify files whose permissions exceed the authorized level.
- Remove unauthorized read, write, and execute access using `chmod`.
- Verify each change by testing access, not only by re-reading the mode string.

---

## Test Accounts

| Account | Relationship to the files | Permission class tested |
|---|---|---|
| `researcher2` | Owner of everything in `projects` | user (`u`) |
| `researcher3` | Member of `research_team`, not the owner | group (`g`) |
| `outsider` | Not the owner and not in `research_team` | other (`o`) |

## Access Policy

| Item | Authorized access |
|---|---|
| `project_k.txt`, `project_r.txt`, `project_t.txt` | Owner and group read/write; others read-only. Nobody outside the team may write. |
| `project_m.txt` | Restricted: owner read/write only. |
| `.project_x.txt` | Archived: nobody may write; owner and group may read. |
| `drafts/` | Owner only. |

---

## Background: Reading a Permission String

`ls -la` shows a 10-character mode string, e.g. `-rw-rw-r--`:

| Position | Meaning |
|---|---|
| 1 | File type — `-` file, `d` directory |
| 2–4 | **User (owner)** permissions: read `r`, write `w`, execute `x` |
| 5–7 | **Group** permissions |
| 8–10 | **Other** (everyone else) permissions |

A dash (`-`) in any slot means that permission is not granted.

---

## Procedure

### 1. Check the current permissions

```bash
ls -la
```

```
drwxr-xr-x 3 researcher2 research_team 4096 Dec 26 22:24 .
drwxr-xr-x 3 researcher2 research_team 4096 Dec 26 22:24 ..
-rw--w---- 1 researcher2 research_team   23 Dec 26 22:24 .project_x.txt
drwxr-x--- 2 researcher2 research_team 4096 Dec 26 22:24 drafts
-rw-rw-rw- 1 researcher2 research_team   22 Dec 26 22:24 project_k.txt
-rw-r----- 1 researcher2 research_team   22 Dec 26 22:24 project_m.txt
-rw-rw-r-- 1 researcher2 research_team   22 Dec 26 22:24 project_r.txt
-rw-rw-r-- 1 researcher2 research_team   22 Dec 26 22:24 project_t.txt
```

The hidden file `.project_x.txt` only appears because of the `-a` flag, which is why I use
`ls -la` rather than `ls -l`. An audit that skips hidden files would have missed one of the
four problems.

### 2. Confirm the exposure before changing anything

Each of these succeeded against the starting state, which is what makes them findings:

| Account | Action | Result |
|---|---|---|
| `outsider` | Append a line to `project_k.txt` | Succeeded — file tampered by a non-team account |
| `researcher3` | Read `project_m.txt` | Succeeded — restricted file disclosed to the group |
| `researcher3` | Append to `.project_x.txt` | Succeeded — archived file modified |
| `researcher3` | Read `.project_x.txt` | Denied — the group could write blind but not read |
| `researcher3` | List `drafts` and read a file in it | Succeeded |

### 3. Remove write access from "other"

`project_k.txt` showed `-rw-rw-rw-`, letting any local account write to it:

```bash
chmod o-w project_k.txt
```

Result: `-rw-rw-r--`. The `outsider` write attempt now returns `Permission denied`; reading
still works, as the policy allows.

### 4. Remove read access from "group"

`project_m.txt` showed `-rw-r-----`. The group had read access to a file restricted to its
owner (it had no write access to remove):

```bash
chmod g-r project_m.txt
```

Result: `-rw-------`. `researcher3` now gets `Permission denied` on read.

### 5. Fix the hidden archived file

`.project_x.txt` showed `-rw--w----`: owner read/write, group **write-only**. An archived
file should not be writable by anyone, and the group should be able to read it. One command
makes all three changes:

```bash
chmod u-w,g-w,g+r .project_x.txt
```

Result: `-r--r-----`. `researcher3` can now read it and can no longer write to it.

### 6. Restrict the `drafts` directory

`drafts` showed `drwxr-x---`. On a directory the `x` bit controls whether an account can
enter and traverse it, so I removed it from the group:

```bash
chmod g-x drafts
```

Result: `drwxr-----`. This was **not sufficient** — see the finding below. The complete fix
also removes group read:

```bash
chmod g-r drafts
```

Final result: `drwx------`.

### 7. Verify

I re-ran `ls -la` and repeated every access attempt from step 2. Final modes, as reported by
`stat -c "%a %A %n"`:

```
664 -rw-rw-r-- project_k.txt
600 -rw------- project_m.txt
664 -rw-rw-r-- project_r.txt
664 -rw-rw-r-- project_t.txt
440 -r--r----- .project_x.txt
700 drwx------ drafts
```

---

## Finding: removing `x` alone does not hide a directory

After `chmod g-x drafts` the mode was `drwxr-----`, and the mode string looked like a
successful lock-down. Testing from `researcher3` showed otherwise:

| Action as `researcher3` | Result with `drwxr-----` |
|---|---|
| `cd drafts` | `Permission denied` |
| `cat drafts/draft_1.txt` | `Permission denied` |
| `ls drafts` | **Succeeded — printed `draft_1.txt`** |

Read permission on a directory allows listing the names inside it, independently of the
execute bit. The group could no longer enter the directory or open its files, but could
still see what the files were called. Filenames are frequently sensitive in their own right
(project code names, people's names, dates), so "owner only" was not actually met.

Removing group read as well (`chmod g-r drafts`, giving `drwx------`) closed it:
`ls drafts` as `researcher3` then returned `cannot open directory 'drafts': Permission
denied`, while the owner could still list and read normally.

The lesson I took from this is the reason the lab now tests access from other accounts:
a mode string tells you what you set, not whether it achieves the policy.

---

## Results

| File / dir | Before | Action | After | Access test after the change |
|---|---|---|---|---|
| `project_k.txt` | `-rw-rw-rw-` | `chmod o-w` | `-rw-rw-r--` | `outsider` write denied; read allowed |
| `project_m.txt` | `-rw-r-----` | `chmod g-r` | `-rw-------` | `researcher3` read denied |
| `.project_x.txt` | `-rw--w----` | `chmod u-w,g-w,g+r` | `-r--r-----` | `researcher3` write denied; read allowed |
| `drafts/` | `drwxr-x---` | `chmod g-x` then `chmod g-r` | `drwx------` | `researcher3` cannot enter, list, or read |

`project_r.txt` and `project_t.txt` already matched the policy and were left unchanged.

---

## `chmod` Quick Reference (symbolic mode)

| Target | Meaning |
|---|---|
| `u` | user / owner |
| `g` | group |
| `o` | other |
| `a` | all |

| Operator | Effect |
|---|---|
| `+` | add permission |
| `-` | remove permission |
| `=` | set exactly |

Example: `chmod u+rwx,g-w,o-rwx file` adds full owner access, removes group write, and
removes all access for others. Symbolic `+`/`-` changes only the named bits and leaves the
rest as they were; `=` (or an octal mode such as `chmod 700 drafts`) sets the whole class
and would have avoided the half-finished state in the finding above.

---

## Security Considerations

- **Least privilege:** each file should grant the minimum access required. A world-writable
  file lets any local account tamper with data, as the `outsider` test demonstrated.
- **Fixing permissions does not undo damage.** The lines appended to `project_k.txt` and
  `.project_x.txt` during the "before" tests were still in those files after remediation.
  In a real incident, correcting the mode is containment; the file's integrity still has to
  be checked against a known-good copy or hash.
- **Directory bits differ from file bits:** on a directory, `r` lists names, `x` allows
  entry and access to the contents, and `w` (with `x`) allows creating and deleting entries.
  All of the unwanted bits have to go, not only `x`.
- **Verify by testing:** re-reading `ls -la` confirms what was set. Attempting the access
  from an account in the relevant class confirms what it achieves.
- **Scope of this lab:** it covers the classic owner/group/other mode bits only. It does not
  cover ACLs (`getfacl`/`setfacl`), the setuid/setgid/sticky bits, or `umask`, any of which
  can change effective access on a real system. The root account bypasses these checks
  entirely.

---

## Screenshots

These images are rendered from the recorded terminal session in
[`./artifacts/validation-transcript.txt`](./artifacts/validation-transcript.txt), not
photographs of a desktop window; the text in them is the unmodified command output. The
prefix before each `$` names the account that ran the command.

**Starting modes and what they allowed**

![Starting ls -la output and successful unauthorized access attempts](./screenshots/before-state.png)

**Remediation and the same access attempts repeated**

![chmod commands, resulting modes, and access attempts now denied](./screenshots/remediation.png)

**The `drafts` finding, the fix, and the final state**

![Group can still list drafts after g-x; fixed with g-r; final modes](./screenshots/drafts-finding.png)

---

*Performed in a controlled lab environment. Paths and filenames are from a training
scenario, recreated with throwaway accounts; no production systems were modified.*
