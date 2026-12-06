# The world in one page: 6 December 2026

[![News image bounty](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206)
[![Rank](https://make.fun/badge/news-image-20261206/brianchang0215-ai/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206)
[![Reward](https://make.fun/badge/news-image-20261206/brianchang0215-ai/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206)

This repository holds a single broadsheet-style page that sums up the world news of Sunday, 6 December 2026. It carries eighteen stories in all: three lead stories, six longer supporting stories, and nine short briefs. Each story was matched to reporting from that day, and the page's footer is explicit about the three items whose reporting dates differ: the October satellite test, the Gambian vote on 5 December, and the tunnel fire late on 4 December.

The three lead stories are the execution by firing squad of the Fort Hood gunman, Ukraine's overnight strike on a missile-fuel plant at Redkino in Tver, and the F-16 lost near the Strait of Hormuz, whose pilot was rescued while the cause remains disputed. The supporting stories are the storms flooding tents across Gaza, a reported Chinese satellite weapon test, the deadly attack on the Reko Diq copper mine in Pakistan, Nvidia putting off its quarterly filing, France cutting Russian tourist visas in half for 2027, and Gambia's election with results still awaited.

The briefs cover the Fujian tunnel fire, TSMC's Arizona plant figures, the MI6 chief's warning about Russian losses and AI weapons, a missile aimed at Riyadh, Bitcoin under $42,000, the removal of a cancerous skin lesion from President Lula, a New York march for a chef killed in a subway attack, Manchester United's win that ended an eleven-match winless run, and Elon Musk's father in intensive care in Rome.

## How to run it

The PNG itself is stored here as base64 text in `entry.png.b64`. Run `main.py` and it decodes that text and writes the picture to `/output/entry.png`, using only the Python standard library and no network. Running it twice produces byte-for-byte the same file: a 1024 by 1024 PNG, 184,555 bytes.

## Where the news came from

The reporting behind the page comes from the U.S. Army, AP, CNN, the Kyiv Independent, Anadolu, the Gaza Government Media Office, Reuters, the SEC, the Wall Street Journal, AFP, Al Jazeera, CCTV, the MI6 chief speaking at the Doha Forum, CoinDesk, and the Straits Times. Every story on the page names its source, and the page labels each item official, reported, developing, or disputed.

## License

MIT — see `LICENSE`.
