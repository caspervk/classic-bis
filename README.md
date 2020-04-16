# World of Warcraft Classic BiS List
Check out the [wiki](https://git.caspervk.net/caspervk/classic-bis/wiki) for the latest BiS lists.

#### Easy compile-and-commit: a reminder for the author
```bash
git clone git@git.caspervk.net:caspervk/classic-bis.git
cd classic-bis
git clone git@git.caspervk.net:caspervk/classic-bis.wiki.git wiki
python3 -m bis lists/phase-4 markdown --priorities lists/phase-4/_priorities.csv > wiki/Phase-4.md
python3 -m bis lists/phase-4 lua --priorities lists/phase-4/_priorities.csv > MediBiS/BiSList.lua
cd wiki/
git commit -a -m "Update Phase 4"
git push
```
