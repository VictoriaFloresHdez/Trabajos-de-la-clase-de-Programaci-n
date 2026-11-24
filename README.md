# Domingos primeros del mes

## Info:
El 1 de enero de 1900 fue lunes.
Septiembre, abril, junio y noviembre tienen treinta días.
Todos los demás tienen treinta y uno, excepto febrero, que tiene veintiocho, llueva o haga sol.
Y en los años bisiestos, veintinueve.
Un año bisiesto ocurre en cualquier año divisible por 4, pero no en un siglo a menos que sea divisible por 400.
¿Cuántos domingos cayeron en primer día de mes durante el siglo XX (del 1 de enero de 1901 al 31 de diciembre de 2000)?

## Codigo

```python
domingo = 0
for año in range(1900, 2001):
    for mes in range(1, 13):
        if mes == 2:
            if (año % 4 == 0 and año % 100 != 0) or (año % 400 == 0):
                dias = 29
            else:
                dias = 28
        elif mes in [4, 6, 9, 11]:
            dias = 30
        else:
            dias = 31

        for dia in range(1, dias + 1):
            if año == 1900 and mes == 1 and dia == 1:
                dia_semana = 1
            else:
                dia_semana = (dia_semana + 1) % 7

            if dia_semana == 0 and dia == 1 and año >= 1901:
                domingo += 1
print(f"Total domingos hasta ahora: {domingo}")
```
##