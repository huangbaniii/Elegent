import serial
import time
import socket

# 服务端为tcp方式，客户端也采用tcp方式  默认参数即为tcp
client = socket.socket()
# 访问的服务器的ip和端口
ip_port = ('192.168.137.100', 8888)
# 连接主机
client.connect(ip_port)

ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=1)  #第一个参数为串口名，可通过设备管理器查询

for times in range(1, 30):  # 表示发送的次数，即无人机的不同位置数目
    ser.close()
    time.sleep(1)
    ser.open()
    
    if ser.is_open:
        print('串口已打开')
    else:
        print('串口打开失败')
    ser.flushInput()  # 清除rssi串口数据
    
    data_list = []  # 存放从串口接收到的数据
    data_time = 0
    nodata_time = 0
    while True:
        if ser.in_waiting:
            data = ser.read(1)
            hex_data = data.hex()
            data_list.append(hex_data)
            data_time = time.time()
        else:
            nodata_time = time.time()
        
        if data_time == 0:  # 说明还没开始接收数据
            print('wait data')
        elif data_time > 0 and nodata_time - data_time < 10:  # 说明正在接收
            # print('receiving')
            pass
        else:
            break  # nodata_time - data_time > 3表明没有数据的时间超过3秒

    data_str = ''  # 开始对data_list中的数据进行处理并保存到data.txt中
    print(data_list)
    x = 1 # 用来标记是开头的7e还是结尾的7e
    y = 0 # 用来标记两个7e之间的距离
    for i in data_list:
        if str(i)=='7e' and x==1:  # x=1表示是开头的7E
            data_str = data_str + str(i) + ' '
            x = 2
        #if str(i)=='7e' and x==1 and y>0:  # y>0表明开头的7E丢了，此时是结尾的7E
            #data_str = data_str + str(i) + '\n'
            #x = 1
        elif str(i)=='7e' and x==2 and y>=32:  # x=2表示是结尾的7E,后面要加回车
            data_str = data_str + str(i) + '\n'
            x = 1
            y = 0
        else:
            data_str = data_str + str(i) + ' '
            y = y+1
    
    str_data_name = 'data6_' + str(times) + '.txt'  # 不同发送次数下，将数据存放为不同的文件名
    with open(str_data_name, 'a+') as F:
        F.write(data_str)
    mark = '6_' + str(times)  # 给主机发送一个消息，标记自己的ip号，并表示自己可以发送数据了
    client.send(mark.encode())
    while True:
        data = client.recv(1024)
        if data == b'can send':  # 如果接收到主机那边传来消息可以发送文件，则跳出循环发送文件
            with open('/home/pi/Testbed_Multi_node/data6_' + str(times) + '.txt','rb') as f:
                #按每一段分割文件上传
                for i in f:
                    client.send(i)
                    #等待接收完成标志
                    data_suc=client.recv(1024)
                    #判断是否真正接收完成
                    if data_suc != b'success':
                        break
                    #给服务端发送结束信号
            client.send('quit'.encode())
        elif data == b'finish':
            break
            
            




