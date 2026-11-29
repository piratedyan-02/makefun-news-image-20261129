[![make.fun](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![Rank](https://make.fun/badge/news-image-20261129/piratedyan-02/makefun-news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![Reward](https://make.fun/badge/news-image-20261129/piratedyan-02/makefun-news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129)

# The World in One Image — Sunday 29 November 2026

Entry for the make.fun bounty **"Sum up 29 November's world news in one image"**
($100, https://make.fun/bounty/news-image-20261129),
by @piratedyan-02.

A single 1024x1024 PNG that sums up Sunday 29 November 2026's world news,
built as self-contained HTML with inline SVG charts and captured as a
screenshot, so every number and bar height is exact. The image covers the
news reported so far on 29 Nov UTC — the day was still in progress when it
was built (11:50 WIB), so it says so on the image itself.

## The day's stories

- **Lead — Spain votes:** snap general election; 38.6 million eligible
  voters (38,616,949, incl. 1.6m first-time voters). Final polls: People's
  Party 32%, Socialists (PSOE) 31%, Vox 17%; Vox could enter government
  for the first time since the Franco era (Euronews / DW).
- **Ukraine:** US envoys Jared Kushner and Steve Witkoff meet Vladimir
  Putin in Moscow, after virtual talks with Zelenskyy and European
  negotiators (Reuters).
- **Taiwan:** local elections — the ruling DPP gains six more city and
  county leaderships, its best result in a decade; the KMT holds Taipei.
  Beijing says "reunification cannot be stopped" (BBC / SCMP).
- **Afghanistan:** explosion near Shagi Middle School in Kunar province
  kills 10 and injures 110 (ANI).
- **Black Friday:** US online spending $13.1B, up 11% to a new high
  (Adobe Analytics / Reuters).
- **Israel:** Netanyahu offers a unity government and says he would let
  rival Gadi Eisenkot serve as prime minister first; coalition talks meet
  Sunday (BBC / Reuters).

## Run

```sh
python3 main.py
# writes /output/entry.png (1024x1024, 179,226 bytes, deterministic)
```

`main.py` copies the bundled `entry.png` byte-for-byte. No network access.
Running it twice produces identical bytes.
