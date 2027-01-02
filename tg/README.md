# Telegram kunlik postlar (@BILLISEM_BLOG)

Boshlanish: 2027-01-03 (1-kun), 30 kun. Vaqtlar (Asia/Seoul):
- 10:00  `python3 tg/send.py words`   TOPIK 2, 40 ta so'z (HTML fayl)
- 19:00  `python3 tg/send.py kiip`    KIIP 5 mavzusi (matn)
- 22:00  `python3 tg/send.py gram`    TOPIK 2 grammatika (matn)
- 12:00  `python3 tg/send.py visa`    Koreyadagi vizalar (matn)
- bir martalik: `python3 tg/send.py k31`  (31-dekabrda chiqmagan post)

Token: faqat `TG_BOT_TOKEN` env o'zgaruvchisidan. Hech qachon chop etilmaydi.
Takror yubormaslik: `tg/sent/<tur>_<kun>` fayli; yuborilgach commit qilinadi.
Tekshirish: `python3 tg/build_words.py` (so'zlar), `python3 tg/send.py words --day N --dry`.
