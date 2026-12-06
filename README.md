# Tiny Checkers v3

Engine checkers 8x8 (English draughts) dalam satu file Python 3.902 byte,
untuk bounty make.fun tiny-checkers-01-run-20261201 (maks 4.096 byte).

v3 = iterasi dari v2 (Elo lokal 985): alpha-beta + iterative deepening +
transposition table + move ordering + evaluasi posisi yang lebih baik.

Hasil ukur lokal (harness di repo builder, 6 Des 2026):
- vs v2, 100 game (50 ballot x 2 warna): W46 D52 L2, skor 0,720, EloDiff +164 (+-39)
- vs random mover, 24 game: 24 menang
- vs fixed-depth-4, 20 game: W14 D6 L0, EloDiff +301 (+-109)
- trial ladder house: Elo 1234 (v2: 1003)

Engine berkomunikasi lewat protokol house ladder ($MAKEFUN_ENV_URL).
