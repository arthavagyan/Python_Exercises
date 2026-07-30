# 🎯 Exam Rank 02 — Level 1

> **Средне-лёгкий уровень.** Появляются: `malloc`, битовые операции, работа с двумя строками. Если Level 0 — разминка, то Level 1 — уже серьёзнее.

---

## 1. alpha_mirror
**Задача:** Заменить каждую букву «зеркальной» в алфавите. a↔z, b↔y, c↔x...

**Формула:** `'a' + 'z' - c` (для строчных), `'A' + 'Z' - c` (для заглавных)

```c
#include <unistd.h>
int main(int argc, char **argv)
{
    if (argc == 2)
    {
        int i = -1;
        while (argv[1][++i])
        {
            char c = argv[1][i];
            if (c >= 'a' && c <= 'z') c = 'z' - c + 'a';
            else if (c >= 'A' && c <= 'Z') c = 'Z' - c + 'A';
            write(1, &c, 1);
        }
    }
    write(1, "\n", 1);
}
```
**Запомни:** `'a' + 'z' = 219`. Формула `'z' - c + 'a'` = зеркало.

---

## 2. camel_to_snake
**Задача:** `hereIsACamelCaseWord` → `here_is_a_camel_case_word`

**Алгоритм:** Если буква заглавная → вывести `_` + строчную версию.

```c
#include <unistd.h>
int main(int argc, char **argv)
{
    if (argc == 2)
    {
        int i = -1;
        while (argv[1][++i])
        {
            char c = argv[1][i];
            if (c >= 'A' && c <= 'Z')
            {
                write(1, "_", 1);
                c += 32;
            }
            write(1, &c, 1);
        }
    }
    write(1, "\n", 1);
}
```

---

## 3. snake_to_camel
**Задача:** `here_is_a_snake_case_word` → `hereIsASnakeCaseWord`

**Алгоритм:** Если символ `_` → пропустить и следующую букву сделать заглавной.

```c
#include <unistd.h>
int main(int argc, char **argv)
{
    if (argc == 2)
    {
        int i = -1;
        while (argv[1][++i])
        {
            char c = argv[1][i];
            if (c == '_')
            {
                i++;
                c = argv[1][i];
                if (c >= 'a' && c <= 'z')
                    c -= 32;
            }
            write(1, &c, 1);
        }
    }
    write(1, "\n", 1);
}
```

---

## 4. do_op
**Задача:** 3 аргумента: число оператор число. Вывести результат. Разрешены `atoi` и `printf`.

```c
#include <stdio.h>
#include <stdlib.h>
int main(int argc, char **argv)
{
    if (argc == 4)
    {
        int a = atoi(argv[1]);
        int b = atoi(argv[3]);
        if (argv[2][0] == '+') printf("%d", a + b);
        else if (argv[2][0] == '-') printf("%d", a - b);
        else if (argv[2][0] == '*') printf("%d", a * b);
        else if (argv[2][0] == '/') printf("%d", a / b);
        else if (argv[2][0] == '%') printf("%d", a % b);
    }
    printf("\n");
}
```
**Запомни:** Здесь `printf` и `atoi` РАЗРЕШЕНЫ!

---

## 5. ft_atoi
**Задача:** Конвертация строки в int (как стандартный atoi). Пропуск пробелов, знак, цифры.

```c
int ft_atoi(const char *str)
{
    int i = 0, sign = 1, result = 0;
    while (str[i] == ' ' || (str[i] >= 9 && str[i] <= 13))
        i++;
    if (str[i] == '-' || str[i] == '+')
    {
        if (str[i] == '-')
            sign = -1;
        i++;
    }
    while (str[i] >= '0' && str[i] <= '9')
    {
        result = result * 10 + (str[i] - '0');
        i++;
    }
    return result * sign;
}
```
**Запомни:** Пробелы (и `\t\n\v\f\r` = ASCII 9-13) → знак → цифры. Только один знак!

---

## 6. ft_strcmp
**Задача:** Воспроизвести `strcmp`.
```c
int ft_strcmp(char *s1, char *s2)
{
    int i = 0;
    while (s1[i] && s1[i] == s2[i])
        i++;
    return (unsigned char)s1[i] - (unsigned char)s2[i];
}
```

---

## 7. ft_strcspn
**Задача:** Воспроизвести `strcspn` — длина начального сегмента `s`, не содержащего символов из `reject`.
```c
#include <stddef.h>
size_t ft_strcspn(const char *s, const char *reject)
{
    size_t i = 0;
    while (s[i])
    {
        int j = 0;
        while (reject[j])
        {
            if (s[i] == reject[j])
                return i;
            j++;
        }
        i++;
    }
    return i;
}
```

---

## 8. ft_strdup
**Задача:** Воспроизвести `strdup` — malloc + копия строки.
```c
#include <stdlib.h>
char *ft_strdup(char *src)
{
    int len = 0;
    while (src[len])
        len++;
    char *dup = malloc(len + 1);
    if (!dup)
        return NULL;
    int i = -1;
    while (++i <= len)
        dup[i] = src[i];
    return dup;
}
```
**Запомни:** `malloc(len + 1)` — +1 для `\0`!

---

## 9. ft_strrev
**Задача:** Перевернуть строку in-place.
```c
char *ft_strrev(char *str)
{
    int i = 0, j = 0;
    while (str[j])
        j++;
    j--;
    while (i < j)
    {
        char tmp = str[i];
        str[i] = str[j];
        str[j] = tmp;
        i++;
        j--;
    }
    return str;
}
```

---

## 10. inter
**Задача:** Вывести символы, которые есть в ОБЕИХ строках (без дубликатов, в порядке первой строки).

**Ключ:** Массив `seen[256]` для отслеживания дубликатов.

```c
#include <unistd.h>
int main(int argc, char **argv)
{
    if (argc == 3)
    {
        int seen[256] = {0};
        int i = -1;
        while (argv[1][++i])
        {
            int j = -1;
            while (argv[2][++j])
            {
                if (argv[1][i] == argv[2][j] && !seen[(unsigned char)argv[1][i]])
                {
                    seen[(unsigned char)argv[1][i]] = 1;
                    write(1, &argv[1][i], 1);
                    break;
                }
            }
        }
    }
    write(1, "\n", 1);
}
```
**Запомни:** Массив `int seen[256] = {0}` — классический паттерн для дедупликации символов.

---

## 11. union
**Задача:** Вывести ВСЕ уникальные символы из обеих строк (без дубликатов).

```c
#include <unistd.h>
int main(int argc, char **argv)
{
    if (argc == 3)
    {
        int seen[256] = {0};
        int s = 0;
        while (s < 2)
        {
            int i = -1;
            while (argv[s + 1][++i])
            {
                if (!seen[(unsigned char)argv[s + 1][i]])
                {
                    seen[(unsigned char)argv[s + 1][i]] = 1;
                    write(1, &argv[s + 1][i], 1);
                }
            }
            s++;
        }
    }
    write(1, "\n", 1);
}
```
**Запомни:** Похоже на `inter`, но проще — пройти обе строки подряд, выводить если ещё не видели.

---

## 12. wdmatch
**Задача:** Можно ли собрать 1-ю строку из символов 2-й (сохраняя порядок)?

```c
#include <unistd.h>
int main(int argc, char **argv)
{
    if (argc == 3)
    {
        int i = 0, j = 0;
        while (argv[1][i] && argv[2][j])
        {
            if (argv[1][i] == argv[2][j])
                i++;
            j++;
        }
        if (!argv[1][i])
        {
            int k = -1;
            while (argv[1][++k])
                write(1, &argv[1][k], 1);
        }
    }
    write(1, "\n", 1);
}
```
**Запомни:** Два указателя: `i` по первой, `j` по второй. Если `i` дошёл до конца — совпало.

---

## 13. is_power_of_2
```c
int is_power_of_2(unsigned int n)
{
    return (n > 0 && (n & (n - 1)) == 0);
}
```
**Запомни:** `n & (n - 1) == 0` — магическая формула для степени двойки!

---

## 14. print_bits
**Задача:** Вывести байт в двоичном виде (8 бит). **БЕЗ `\n`!**
```c
#include <unistd.h>
void print_bits(unsigned char octet)
{
    int i = 7;
    while (i >= 0)
    {
        char c = ((octet >> i) & 1) + '0';
        write(1, &c, 1);
        i--;
    }
}
```

---

## 15. reverse_bits
**Задача:** Перевернуть биты в байте.
```c
unsigned char reverse_bits(unsigned char octet)
{
    unsigned char result = 0;
    int i = 8;
    while (i--)
    {
        result = (result << 1) | (octet & 1);
        octet >>= 1;
    }
    return result;
}
```

---

## 16. swap_bits
**Задача:** Поменять половинки байта (старшие 4 бита ↔ младшие 4 бита).
```c
unsigned char swap_bits(unsigned char octet)
{
    return ((octet >> 4) | (octet << 4));
}
```
**Запомни:** Одна строка! Сдвиг на 4 вправо | сдвиг на 4 влево.

---

## 17. max
```c
int max(int *tab, unsigned int len)
{
    if (len == 0)
        return 0;
    int m = tab[0];
    unsigned int i = 1;
    while (i < len)
    {
        if (tab[i] > m)
            m = tab[i];
        i++;
    }
    return m;
}
```

---

## 18. last_word
**Задача:** Вывести последнее слово строки.
```c
#include <unistd.h>
int main(int argc, char **argv)
{
    if (argc == 2)
    {
        int i = 0;
        while (argv[1][i])
            i++;
        i--;
        while (i >= 0 && (argv[1][i] == ' ' || argv[1][i] == '\t'))
            i--;
        int end = i;
        while (i >= 0 && argv[1][i] != ' ' && argv[1][i] != '\t')
            i--;
        i++;
        while (i <= end)
            write(1, &argv[1][i++], 1);
    }
    write(1, "\n", 1);
}
```

---

## 🧠 Шпаргалка Level 1

| Паттерн | Где |
|---------|-----|
| `seen[256]` массив дедупликации | `inter`, `union` |
| Два указателя (two pointers) | `wdmatch` |
| Битовые операции `>> << & \|` | `print_bits`, `reverse_bits`, `swap_bits`, `is_power_of_2` |
| `n & (n-1) == 0` | `is_power_of_2` |
| `malloc(len + 1)` | `ft_strdup` |
| Зеркало: `'z' - c + 'a'` | `alpha_mirror` |
| camelCase ↔ snake_case | Заглавная → `_` + строчная, и наоборот |
