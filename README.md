# regex-test

Ngetes regex langsung dari terminal: berapa match, grupnya apa, kalau di-sub jadi apa.

## Pakai

```bash
python3 regex_test.py '\d+' 'order 12 item 345'
python3 regex_test.py '\d+' 'order 12 item 345' --groups -c
python3 regex_test.py '(\w+)@(\w+)' 'a@b c@d' --sub '\2:\1'
cat app.log | python3 regex_test.py 'ERROR|WARN' - --count
```

Exit code 1 kalau nol ada match, jadi enak dipakai di pipeline.

MIT (c) LALA
