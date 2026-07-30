# 🎯 Exam Rank 02 — Level 0

> **Самый лёгкий уровень.** Базовые навыки: работа со строками, `write`, циклы, условия. Запомни паттерны — Level 0 решается за 2-5 минут.

## 📋 Общие правила
- Почти везде только `write` (без `printf`!)
- Всегда проверяй количество аргументов — если не совпадает, выводи `\n`
- Программы: `main(int argc, char **argv)`. Функции — заданный прототип.

---

## 1. first_word
**Задача:** Вывести первое слово строки.

**Алгоритм:** Пропусти пробелы/табы → печатай до следующего пробела/таба.

```c
#include <unistd.h>
int main(int argc, char **argv)
{
    if (argc == 2)
    {
        int i = 0;
        while (argv[1][i] && (argv[1][i] == ' ' || argv[1][i] == '\t'))
            i++;
        while (argv[1][i] && argv[1][i] != ' ' && argv[1][i] != '\t')
            write(1, &argv[1][i++], 1);
    }
    write(1, "\n", 1);
}
```
**Запомни:** Слово ограничено пробелами И табами. Аргументов ровно 2.

---

## 2. fizzbuzz
**Задача:** Числа 1-100. Кратные 3→fizz, 5→buzz, 15→fizzbuzz.

```c
#include <unistd.h>
void ft_putnbr(int n)
{
    char c;
    if (n >= 10)
        ft_putnbr(n / 10);
    c = n % 10 + '0';
    write(1, &c, 1);
}
int main(void)
{
    int i = 1;
    while (i <= 100)
    {
        if (i % 15 == 0)
            write(1, "fizzbuzz", 8);
        else if (i % 3 == 0)
            write(1, "fizz", 4);
        else if (i % 5 == 0)
            write(1, "buzz", 4);
        else
            ft_putnbr(i);
        write(1, "\n", 1);
        i++;
    }
}
```
**Запомни:** Проверяй `% 15` ПЕРВЫМ! Нужна `ft_putnbr` для вывода числа.

---

## 3. ft_putstr
**Задача:** Вывести строку. Это ФУНКЦИЯ, не программа.
```c
#include <unistd.h>
void ft_putstr(char *str)
{
    while (*str)
        write(1, str++, 1);
}
```

---

## 4. ft_strcpy
**Задача:** Копия `strcpy`. Из `s2` в `s1`, вернуть `s1`.
```c
char *ft_strcpy(char *s1, char *s2)
{
    int i = -1;
    while (s2[++i])
        s1[i] = s2[i];
    s1[i] = '\0';
    return s1;
}
```
**Запомни:** Не забудь `\0` в конце!

---

## 5. ft_strlen
```c
int ft_strlen(char *str)
{
    int i = 0;
    while (str[i])
        i++;
    return i;
}
```

---

## 6. ft_swap
```c
void ft_swap(int *a, int *b)
{
    int tmp = *a;
    *a = *b;
    *b = tmp;
}
```

---

## 7. repeat_alpha
**Задача:** Каждую букву повторить по алфавитному индексу (a=1, b=2... z=26).
```c
#include <unistd.h>
int main(int argc, char **argv)
{
    if (argc == 2)
    {
        int i = 0;
        while (argv[1][i])
        {
            int count = 1;
            if (argv[1][i] >= 'a' && argv[1][i] <= 'z')
                count = argv[1][i] - 'a' + 1;
            else if (argv[1][i] >= 'A' && argv[1][i] <= 'Z')
                count = argv[1][i] - 'A' + 1;
            while (count--)
                write(1, &argv[1][i], 1);
            i++;
        }
    }
    write(1, "\n", 1);
}
```

---

## 8. rev_print
**Задача:** Строка задом наперёд.
```c
#include <unistd.h>
int main(int argc, char **argv)
{
    if (argc == 2)
    {
        int i = 0;
        while (argv[1][i])
            i++;
        while (--i >= 0)
            write(1, &argv[1][i], 1);
    }
    write(1, "\n", 1);
}
```

---

## 9. rot_13
**Задача:** Сдвиг каждой буквы на 13 позиций. a→n, n→a, z→m.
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
            if ((c >= 'a' && c <= 'm') || (c >= 'A' && c <= 'M'))
                c += 13;
            else if ((c >= 'n' && c <= 'z') || (c >= 'N' && c <= 'Z'))
                c -= 13;
            write(1, &c, 1);
        }
    }
    write(1, "\n", 1);
}
```
**Запомни:** a-m/A-M → +13, n-z/N-Z → -13

---

## 10. rotone
**Задача:** Сдвиг на 1. z→a, Z→A.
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
            if ((c >= 'a' && c <= 'y') || (c >= 'A' && c <= 'Y'))
                c += 1;
            else if (c == 'z') c = 'a';
            else if (c == 'Z') c = 'A';
            write(1, &c, 1);
        }
    }
    write(1, "\n", 1);
}
```

---

## 11. search_and_replace
**Задача:** 3 аргумента: строка + символ-цель + символ-замена.
```c
#include <unistd.h>
int main(int argc, char **argv)
{
    if (argc == 4 && argv[2][0] && !argv[2][1] && argv[3][0] && !argv[3][1])
    {
        int i = -1;
        while (argv[1][++i])
        {
            if (argv[1][i] == argv[2][0])
                write(1, &argv[3][0], 1);
            else
                write(1, &argv[1][i], 1);
        }
    }
    write(1, "\n", 1);
}
```
**Запомни:** 2-й и 3-й аргументы — одиночные символы! Проверяй `!argv[2][1]`.

---

## 12. ulstr
**Задача:** Инвертировать регистр (upper↔lower).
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
            if (c >= 'a' && c <= 'z') c -= 32;
            else if (c >= 'A' && c <= 'Z') c += 32;
            write(1, &c, 1);
        }
    }
    write(1, "\n", 1);
}
```
**Запомни:** Разница регистров = 32. Строчная→заглавная: -32, заглавная→строчная: +32.

---

## 🧠 Шпаргалка Level 0

| Паттерн | Где |
|---------|-----|
| Пропуск пробелов/табов | `first_word` |
| ft_putnbr через write | `fizzbuzz` |
| Сдвиг в алфавите | `rot_13`, `rotone`, `repeat_alpha` |
| Разница регистров = 32 | `ulstr` |
| Swap через tmp | `ft_swap` |
| Проверка argc | ВСЕ программы |
