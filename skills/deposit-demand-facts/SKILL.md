---
name: deposit-demand-facts
description: "Checks a security deposit letter and rejects any amount or legal threat that is not in the lease notes. Use when writing a deposit demand or a move-out refund request."
license: MIT
---

# Deposit demand

Every number is in the lease notes. The letter does not cite a statute, a penalty, or a lawsuit.

This is for Renters asking for a deposit back. The script is the gate. Fix the draft until `pass` is true. Do not send, post, file, or submit it.

## Ask for

Paste the records first. The draft may use only names, dates, and amounts copied from those records.

Do not invent numbers, names, dates, or quotes. If an input is missing, ask for it.

## Draft

Use this shape. The file `examples/input.json` is a passing example.

```json
{
  "records": "Unit 4B. Security deposit 1500. Moved out on 2026-01-31. Maple Road.",
  "anchor": "security deposit",
  "fact": "moved out on 2026-01-31",
  "draft": "I moved out on 2026-01-31. The security deposit was 1500. Please mail it to Maple Road."
}
```

## Check

From this skill directory:

```bash
python scripts/check.py check input.json
```

Read `pass` and `violations`. If `pass` is false, change the draft and run the script again. Do not delete a violation to make it pass.

## Show this, then stop

Show the draft and the record each number came from. Do not send it.

Ask: Ship it, or change it?
