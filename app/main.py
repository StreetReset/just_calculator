from app.core import calc
from app.parser import parser

while True:
  expr = input("Введите выражение или 'q' для выхода: ")
  if expr == 'q':
    break

  a, op, b = parser(expr)
  result = calc(a, b, op)
  print("Результат: ", result)

  with open("history.txt", "a", encoding="utf-8") as f:
    f.write(f"{expr} = {result}\n")

