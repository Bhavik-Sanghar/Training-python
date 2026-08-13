CLI File Cabinet

Build a **CLI-based File Cabinet application** where users can create and manage private **vaults** containing `.txt` files.

All data should be stored **locally on the computer using folders and text files**. Do not use a database.

## Core Idea

When the application starts:

```text
=== 📁 FILE CABINET ===

1. Create Vault
2. Open Vault
3. Delete Vault
4. List Vaults
5. Exit

Choose: 2

Available Vaults:

1. Personal
2. Work
3. Projects

Choose vault: 1

Opening: Personal

personal> 
```

Once inside a vault, the user interacts with files.

---

# 📂 Vault

A vault is simply a folder on the computer.

For example:

```text
file_cabinet/
│
├── Personal/
│   ├── notes.txt
│   ├── passwords.txt
│   └── ideas.txt
│
├── Work/
│   ├── meeting.txt
│   └── tasks.txt
│
└── Projects/
    └── project_notes.txt
```

Only `.txt` files should be allowed.

---

# 📄 File Operations

Inside a vault, the user should be able to:

```text
personal> help

Available commands:

ls
create
read
update
delete
rename
search
copy
move
combine
share
info
back
help
exit
```

### List Files

```text
personal> ls

Files:

1. notes.txt
2. ideas.txt
3. tasks.txt
```

### Create File

```text
personal> create notes.txt

Enter file content.
Type END on a new line when finished.

> Today's meeting went well.
> Need to follow up tomorrow.
> END

✓ notes.txt created.
```

### Read File

```text
personal> read notes.txt

=== notes.txt ===

Today's meeting went well.
Need to follow up tomorrow.
```

### Update File

```text
personal> update notes.txt

Current content:

Today's meeting went well.
Need to follow up tomorrow.

Enter new content:
> Today's meeting went very well.
> Follow up with John tomorrow.
> END

✓ File updated.
```

### Delete File

```text
personal> delete notes.txt

Are you sure? (y/n): y

✓ notes.txt deleted.
```

---

# ✏️ Rename

Allow users to rename files.

```text
personal> rename ideas.txt project_ideas.txt

✓ File renamed successfully.
```

---

# 🔍 Search

Allow users to search by filename or file content.

```text
personal> search meeting

Found:

notes.txt
meeting_notes.txt
project.txt
```

You could also support:

```text
search "python"
```

to find files containing the word `python`.

---

# 📋 File Information

The user can inspect a file.

```text
personal> info notes.txt

Name: notes.txt
Size: 245 bytes
Created: 12-Aug-2026
Modified: 12-Aug-2026
Type: Text File
```

---

# 📑 Combine Files

This is one of the interesting features you requested.

The user can combine multiple `.txt` files into one.

```text
personal> combine notes.txt ideas.txt tasks.txt

Enter output filename:
> all_notes.txt

✓ Files combined successfully.

Created:
all_notes.txt
```

Result:

```text
=== notes.txt ===

Today's meeting went well.


=== ideas.txt ===

Build a CLI application.


=== tasks.txt ===

Finish the project.
```

---

# 📤 Share Files

Since this is a local application, "share" can mean **export/copy a file outside the vault**.

For example:

```text
personal> share notes.txt

Where should the file be shared?

1. Desktop
2. Documents
3. Custom path

Choose: 1

✓ notes.txt copied to Desktop.
```

You could also allow:

```text
share notes.txt /home/user/Documents
```

The original file remains inside the vault.

---

# 📥 Import Files

This would be a useful addition.

Allow the user to bring an existing `.txt` file into a vault.

```text
personal> import /home/user/Desktop/ideas.txt

✓ ideas.txt imported into Personal vault.
```

If the file isn't `.txt`:

```text
personal> import photo.jpg

❌ Only .txt files are supported.
```

---

# 📋 Copy & Move

Allow files to be copied or moved between vaults.

```text
personal> copy notes.txt Work

✓ notes.txt copied to Work vault.
```

Or:

```text
personal> move notes.txt Work

✓ notes.txt moved to Work vault.
```

---

# 🔐 Vault Protection

A nice optional feature would be a simple vault password.

Creating a vault:

```text
=== CREATE VAULT ===

Vault name: Personal

Set password: ****
Confirm password: ****

✓ Vault created.
```

Opening:

```text
=== OPEN VAULT ===

Vault: Personal

Password: ****

✓ Access granted.

personal>
```

For a beginner project, you can keep this as a **simple password check** rather than implementing real encryption.

---

# 🗑️ Vault Management

The user should also be able to manage entire vaults.

```text
=== FILE CABINET ===

1. Create Vault
2. Open Vault
3. Delete Vault
4. Rename Vault
5. List Vaults
6. Exit
```

Deleting:

```text
Choose: 3

Vault: Personal

⚠️ This will delete all files inside the vault.

Are you sure? (y/n): y

✓ Vault deleted.
```

---

Start with:

```text
Vaults
 ├── Create
 ├── Delete
 └── Open

Files
 ├── Create
 ├── Read
 ├── Update
 ├── Delete
 ├── Rename
 └── List

Utilities
 ├── Import
 └── Share
```