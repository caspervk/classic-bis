# World of Warcraft Classic BiS List
Check out the [wiki](https://git.caspervk.net/caspervk/classic-bis/wiki) for the latest BiS lists.

#### Easy compile-and-commit: a reminder for the author
```bash
git clone git@git.caspervk.net:caspervk/classic-bis.git
cd classic-bis
git clone git@git.caspervk.net:caspervk/classic-bis.wiki.git wiki
python3 -m bis lists/phase-3 markdown --priorities lists/phase-3/_priorities.csv > wiki/Phase-3.md
python3 -m bis lists/phase-3 lua --priorities lists/phase-3/_priorities.csv > MediBiS/BiSList.lua
cd wiki/
git commit -a -m "Update Phase 2"
git push
```
