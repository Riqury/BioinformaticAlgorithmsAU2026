# HW2. Поиск регуляторных мотивов

## Проверка на Rosalind

- [BA2C — Profile-most Probable k-mer](https://rosalind.info/problems/ba2c/) - Accepted
- [BA2E — Greedy Motif Search with Pseudocounts](https://rosalind.info/problems/ba2e/) - Accepted

## Результат для теста BA2E

Найденные мотивы:

```text
TACGGATGTCGC
GACGGCTATCGC
GACGGTAGTCGC
TACGGGTGTCGC
AACGGAACTCGC
AACGGTTCTCGC
GACGGCACTCGC
GACGGGGTTCGC
AACGGAACTCGC
CACGGTCGTCGC
GACGGCGGTCGC
AACGGCAGTCGC
GACGGTAGTCGC
GACGGAGATCGC
AACGGTCCTCGC
GACGGCTCTCGC
TACGGACCTCGC
CACGGGCTTCGC
TACGGCCGTCGC
TACGGCCGTCGC
TACGGTCTTCGC
GACGGTCGTCGC
CACGGCTTTCGC
AACGGAGCTCGC
CACGGTATTCGC
Score: 65
```

1. зачем используются pseudocounts

Если какая-то буква в столбце ещё не встречалась, без pseudocounts её вероятность была бы равна 0, и алгоритм никогда бы не выбрал k-мер с такой буквой. Поэтому к счёту каждой из четырёх букв (A, C, G, T) прибавляют по 1. Общее число наблюдений в столбце становится t + 4 (t мотивов плюс 4 добавленные единицы), а вероятность считается как (счёт + 1) / (t + 4). Так у всех букв вероятность больше нуля, а сумма вероятностей в столбце всё равно равна 1.

2. Почему GreedyMotifSearch не гарантирует глобально оптимальный результат?

На каждом шаге он выбирает самый выгодный вариант прямо сейчас. Вариант, который сейчас кажется чуть хуже, мог бы в итоге дать меньший Score, но алгоритм его отбрасывает. К тому же он пробует начинать только с кусочков первой последовательности, поэтому может пропустить действительно лучший набор мотивов в целом.
