# deposit-demand-facts

Renters asking for a deposit back.

Every number is in the lease notes. The letter does not cite a statute, a penalty, or a lawsuit.

The script is the gate. Claude drafts. The script accepts or rejects. Nothing is sent.

## Install

```bash
npx skills add Arshadiqball/deposit-demand-facts
```

Manual:

```bash
cp -r skills/deposit-demand-facts ~/.claude/skills/deposit-demand-facts
```

## Command

```bash
python skills/deposit-demand-facts/scripts/check.py check skills/deposit-demand-facts/examples/input.json
```

## Test

```bash
python -m unittest discover -s tests -v
```

Python 3.11 or newer. The standard library is enough.

## What it does not do

It does not send, post, submit, or log into an account. The last step is a question: ship it, or change it?
