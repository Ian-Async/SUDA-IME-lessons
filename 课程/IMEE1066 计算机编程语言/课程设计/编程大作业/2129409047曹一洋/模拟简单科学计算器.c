#include <stdio.h>
#include <stdlib.h>
#include <math.h>

void calculator() {
    printf("欢迎使用简单科学计算器！\n");
    printf("支持的操作：\n");
    printf("1. 加法 (+)\n");
    printf("2. 减法 (-)\n");
    printf("3. 乘法 (*)\n");
    printf("4. 除法 (/)\n");
    printf("5. 阶乘 (factorial)\n");
    printf("6. 正弦 (sin)\n");
    printf("7. 余弦 (cos)\n");
    printf("8. 指数 (exp)\n");
    printf("9. 求余 (mod)\n");
    printf("10. 开方 (sqrt)\n");
    printf("11. 绝对值 (abs)\n");
    printf("12. 退出\n");

    while (1) {
        int choice;
        printf("请选择要执行的操作 (1-12): ");
        scanf("%d", &choice);

        if (choice == 12) {
            printf("感谢使用！再见！\n");
            break;
        }

        double num;
        if (choice >= 5 && choice <= 11) {
            printf("请输入一个数字: ");
            scanf("%lf", &num);
        }

        if (choice == 1) {
            double a, b;
            printf("请输入第一个数字: ");
            scanf("%lf", &a);
            printf("请输入第二个数字: ");
            scanf("%lf", &b);
            printf("结果: %lf\n", a + b);
        } else if (choice == 2) {
            double a, b;
            printf("请输入第一个数字: ");
            scanf("%lf", &a);
            printf("请输入第二个数字: ");
            scanf("%lf", &b);
            printf("结果: %lf\n", a - b);
        } else if (choice == 3) {
            double a, b;
            printf("请输入第一个数字: ");
            scanf("%lf", &a);
            printf("请输入第二个数字: ");
            scanf("%lf", &b);
            printf("结果: %lf\n", a * b);
        } else if (choice == 4) {
            double a, b;
            printf("请输入第一个数字: ");
            scanf("%lf", &a);
            printf("请输入第二个数字: ");
            scanf("%lf", &b);
            if (b == 0) {
                printf("错误：除数不能为零！\n");
            } else {
                printf("结果: %lf\n", a / b);
            }
        } else if (choice == 5) {
            int num_int = (int)num;
            if (num_int < 0) {
                printf("错误：阶乘的输入必须是非负整数！\n");
            } else {
                int factorial = 1;
                for (int i = 1; i <= num_int; ++i) {
                    factorial *= i;
                }
                printf("结果: %d\n", factorial);
            }
        } else if (choice == 6) {
            printf("结果: %lf\n", sin(num));
        } else if (choice == 7) {
            printf("结果: %lf\n", cos(num));
        } else if (choice == 8) {
            printf("结果: %lf\n", exp(num));
        } else if (choice == 9) {
            double b;
            printf("请输入除数: ");
            scanf("%lf", &b);
            if (b == 0) {
                printf("错误：除数不能为零！\n");
            } else {
                printf("结果: %lf\n", fmod(num, b));
            }
        } else if (choice == 10) {
            if (num < 0) {
                printf("错误：无法对负数进行开方！\n");
            } else {
                printf("结果: %lf\n", sqrt(num));
            }
        } else if (choice == 11) {
            printf("结果: %lf\n", fabs(num));
        } else {
            printf("无效的选择，请重新输入！\n");
        }
    }
}

int main() {
    calculator();
    return 0;
}