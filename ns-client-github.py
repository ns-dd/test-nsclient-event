def reverse_string(s: str) -> str:
  conc = []
  conc = s.split("")
  return " ".join(conc[::-1])
  
if __name__ == "__main__":
  s = "This is a Test Code"
  print(f"the sorted string is now edited :  {reverse_string(s)}")
