#status/in-progress 

```
unsigned char swap_bits(unsigned char octet)  
{  
	return ((octet >> 4) | (octet << 4));  
}
```

```
unsigned char reverse_bits(unsigned char octet)  
{  
	int i = 8;  
	unsigned char res = 0;
	
	while (i > 0)
	{
		res = res * 2 + (octet % 2);
		octet = octet / 2;
		i--;
	}
	return (res);
}
```

```
void print_bits(unsigned char octet)  
{
	int i = 8;  
	unsigned char bit;

	while (i--)
	{
		bit = (octet >> i & 1) + '0';
		write(1, &bit, 1);
	}
}
```

```
void ft_putstr(char const *str)
{
	int i = 0;
  
	while (str[i])
		write(1, &str[i++], 1);
}

int main(int argc, char const *argv[])
{

	int i = 0;
	int j = 0;

	if (argc == 3)
	{
		while (argv[2][j])
			if (argv[2][j++] == argv[1][i])
				i += 1;
	if (!argv[1][i])
		ft_putstr(argv[1]);
}
	write(1, "\n", 1);
	return (0);
}
```

