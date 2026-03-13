def calc(a: float, b: float, op: str) -> float:
  if op == '+':
    return a + b
  elif op == '-':
    return a - b
  elif op == "*":
    return a * b
  elif op == "/":
    return a / b
  else:
    return "Неизвестная операция"
