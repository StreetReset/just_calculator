def parser(expr: str):
  s = expr.replace(" ", "").replace(',' , '.')  
  for i in range(1, len(s)):
    ch = s[i]
    if ch in '+-*/':
      left = s[:i]
      right = s[i+1:]
      return float(left), ch, float(right)
