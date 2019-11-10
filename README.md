# World of Warcraft Classic BiS List
Check out the [wiki](https://git.caspervk.net/caspervk/classic-bis/wiki) for the latest BiS lists.

#### Easy compile-and-commit: a reminder for the author
```bash
git clone git@git.caspervk.net:caspervk/classic-bis.git
cd classic-bis
git clone git@git.caspervk.net:caspervk/classic-bis.wiki.git
python3 bis.py phases/2 > classic-bis.wiki/Phase-2.md
cd classic-bis.wiki/
git commit -a -m "Update Phase 2"
git push
```