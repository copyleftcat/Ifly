#!/usr/bin/python3
import time

print("欢迎使用Ifiy助手。")
print(" ")
while True:
    user_in = input("请输入：").strip().lower()
    if "你好" in user_in or "嗨" in user_in or "hello" in user_in or "hi" in user_in:
        print(" ")
        print("你好，我是Ifly，有什么可以帮你的？")
        print(" ")
    elif user_in == "再见":
        print(" ")
        print("下次再见！")
        print(" ")
        break
    elif user_in == "时间" or user_in == "几点了":
        print(" ")
        print("现在是：")
        print(" ")
        print(time.ctime())
    elif user_in == "帮助":
        print(" ")
        print("你可以说：")
        print("你好、嗨、hello、hi、Hello、Hi、")
        print("时间、几点了、")
        print("帮助、")
        print("再见。")
        print(" ")
    elif "退出" in user_in or "exit" in user_in:
        print(" ")
        print ("Bye bye！")
        break
    else:
        print(" ")
        print("我还不会，说点别的。")
        print(" ")