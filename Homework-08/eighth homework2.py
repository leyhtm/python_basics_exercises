#تابعی بنویسید که یک فایل متنی را دریافت کند و تعداد خطوط آن فایل را برگرداند
def count_file_lines(file_name:str) -> int:
    """
    this function counts a file's lines
    :return: amount of lines
    """
    with open(file=f"{file_name}",mode="r") as f:
        lines=len(f.readlines())
        return lines
result=count_file_lines(file_name=f"leila.txt")
print(result)