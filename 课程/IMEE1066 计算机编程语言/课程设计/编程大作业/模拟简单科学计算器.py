import math

def calculator():
    print("欢迎使用简单科学计算器！")
    print("支持的操作：")
    print("1. 加法 (+)")
    print("2. 减法 (-)")
    print("3. 乘法 (*)")
    print("4. 除法 (/)")
    print("5. 阶乘 (factorial)")
    print("6. 正弦 (sin)")
    print("7. 余弦 (cos)")
    print("8. 指数 (exp)")
    print("9. 求余 (mod)")
    print("10. 开方 (sqrt)")
    print("11. 绝对值 (abs)")
    print("12. 退出")

    while True:
        choice = input("请选择要执行的操作 (1-12): ")

        if choice == '12':
            print("感谢使用！再见！")
            break

        if choice in ['5', '6', '7', '8', '9', '10', '11']:
            num = float(input("请输入一个数字: "))

        if choice == '1':
            a = float(input("请输入第一个数字: "))
            b = float(input("请输入第二个数字: "))
            print("结果:", a + b)
        elif choice == '2':
            a = float(input("请输入第一个数字: "))
            b = float(input("请输入第二个数字: "))
            print("结果:", a - b)
        elif choice == '3':
            a = float(input("请输入第一个数字: "))
            b = float(input("请输入第二个数字: "))
            print("结果:", a * b)
        elif choice == '4':
            a = float(input("请输入第一个数字: "))
            b = float(input("请输入第二个数字: "))
            if b == 0:
                print("错误：除数不能为零！")
            else:
                print("结果:", a / b)
        elif choice == '5':
            num = int(input("请输入一个整数: "))
            if num < 0:
                print("错误：阶乘的输入必须是非负整数！")
            else:
                print("结果:", math.factorial(num))
        elif choice == '6':
            print("结果:", math.sin(num))
        elif choice == '7':
            print("结果:", math.cos(num))
        elif choice == '8':
            print("结果:", math.exp(num))
        elif choice == '9':
            b = float(input("请输入除数: "))
            if b == 0:
                print("错误：除数不能为零！")
            else:
                print("结果:", num % b)
        elif choice == '10':
            if num < 0:
                print("错误：无法对负数进行开方！")
            else:
                print("结果:", math.sqrt(num))
        elif choice == '11':
            print("结果:", abs(num))
        else:
            print("无效的选择，请重新输入！")

calculator()
