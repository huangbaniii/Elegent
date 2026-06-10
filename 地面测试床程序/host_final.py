# 非阻塞模块
import socketserver
import time


# 首先我们需要定义一个类
class MySocketServer(socketserver.BaseRequestHandler):
    # 首先执行setup方法，然后执行handle方法，最后执行finish方法
    # 如果handle方法报错，则会跳过
    # setup与finish无论如何都会执行
    # 一般只定义handle方法即可
    def setup(self):
        pass

    def handle(self):
        # 定义连接变量
        conn = self.request
        client_ip = ':'.join(str(x) for x in self.request.getpeername())
        # 提示信息
        print(client_ip + " 连接成功")
        # 发送消息定义
        msg = "连接成功"
        # 发送消息
        conn.send(msg.encode())
        # 进入循环 不断接收客户端消息
        while True:
            # 接收客户端消息
            data_start = conn.recv(1024) 
            # 打印消息
            print(client_ip + ' send: ' + data_start.decode())
            print(data_start.decode()[0])
            if data_start.decode()[0] == '1':
                conn.send('can send'.encode())
                while True:
                    with open('file' + data_start.decode(),'ab') as f:
                        #接收数据
                        data = conn.recv(1024)
                        if data == b'quit':
                            break
                        #写入文件
                        f.write(data)
                        #接受完成标志
                        conn.send('success'.encode())
                print("文件接收完成")
                conn.send('finish'.encode())  # 表示接收完成，给从机发一个消息，从机跳出循环
            elif data_start.decode()[0] == '2':
                conn.send('can send'.encode())
                while True:
                    with open('file' + data_start.decode(),'ab') as f:
                        #接收数据
                        data = conn.recv(1024)
                        if data == b'quit':
                            break
                        #写入文件
                        f.write(data)
                        #接受完成标志
                        conn.send('success'.encode())
                print("文件接收完成")
                conn.send('finish'.encode())  # 表示接收完成，给从机发一个消息，从机跳出循环
            elif data_start.decode()[0] == '3':
                conn.send('can send'.encode())
                while True:
                    with open('file' + data_start.decode(),'ab') as f:
                        #接收数据
                        data = conn.recv(1024)
                        if data == b'quit':
                            break
                        #写入文件
                        f.write(data)
                        #接受完成标志
                        conn.send('success'.encode())
                print("文件接收完成")
                conn.send('finish'.encode())  # 表示接收完成，给从机发一个消息，从机跳出循环
            elif data_start.decode()[0] == '4':
                conn.send('can send'.encode())
                while True:
                    with open('file' + data_start.decode(),'ab') as f:
                        #接收数据
                        data = conn.recv(1024)
                        if data == b'quit':
                            break
                        #写入文件
                        f.write(data)
                        #接受完成标志
                        conn.send('success'.encode())
                print("文件接收完成")
                conn.send('finish'.encode())  # 表示接收完成，给从机发一个消息，从机跳出循环
            elif data_start.decode()[0] == '5':
                conn.send('can send'.encode())
                while True:
                    with open('file' + data_start.decode(),'ab') as f:
                        #接收数据
                        data = conn.recv(1024)
                        if data == b'quit':
                            break
                        #写入文件
                        f.write(data)
                        #接受完成标志
                        conn.send('success'.encode())
                print("文件接收完成")
                conn.send('finish'.encode())  # 表示接收完成，给从机发一个消息，从机跳出循环
            elif data_start.decode()[0] == '6':
                conn.send('can send'.encode())
                while True:
                    with open('file' + data_start.decode(),'ab') as f:
                        #接收数据
                        data = conn.recv(1024)
                        if data == b'quit':
                            break
                        #写入文件
                        f.write(data)
                        #接受完成标志
                        conn.send('success'.encode())
                print("文件接收完成")
                conn.send('finish'.encode())  # 表示接收完成，给从机发一个消息，从机跳出循环
            else:
                print('continue')
    def finish(self):
        pass


if __name__ == '__main__':
    # 提示信息
    print("正在等待接收数据。。。。")
    # 创建多线程实例
    server = socketserver.ThreadingTCPServer(("192.168.137.100", 8888), MySocketServer)
    # 开启异步多线程，等待连接
    server.serve_forever()


