# mayanksinghshishodia.me

Personal site of Mayank Singh Shishodia, written as a Unix manual page.

- `index.html` is the whole site. No JavaScript, no build step.
- `mayank.1` is the same text as a real manual page. Read it with `man ./mayank.1`.
- `build_man.py` rebuilds `mayank.1` after you edit `index.html`:

      pip install beautifulsoup4
      python3 build_man.py
