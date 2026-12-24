# points = [6, 1, 8, 1, 4]
# mirror = points[:]
# print(points == mirror, points is mirror)
# points[0] = 10

# print(points[0], mirror[0])
# print(points == mirror, points is mirror)
# print(len(points))

# i = 0
# hits = 0
# while i < len(points):
#     if points[i] > 3:
#         hits += 1
#     i += 1
# print(hits)




# t = (4, 7, 1, 7)
# head, *tail = t
# print(head, tail)
# print(sorted(t))
# print(7 in t, 3 not in t)

# s = set(t)
# print(len(s))
# s2 = {7, 1, 9}
# print(s & s2, s | s2)


# menu = {"面条": 12, "米饭": 22}
# menu["饺子"] = 30
# menu.update({"面条": 15})
# print(len(menu))
# print("面条" in menu, 22 in menu)
# print(menu.get("汉堡", 0))

# keys = []
# for k in menu:
#     keys.append(k)
# print(keys)

# i = 0
# while i < len(keys):
#     k = keys[i]
#     if menu[k] > 15:
#         print(k)
#     i += 1




# word = "banana"
# print(word[1:4])         # ana
# print("na" in word, "q" not in word)
# print(word + " juice", word * 2)

# i = 0
# vowels = "aeiou"
# count = 0
# while i < len(word):
#     if word[i] in vowels:
#         count += 1
#     i += 1
# print(count)
# print(f"length: {len(word)}")



# dishes = ["宫保鸡丁", "麻婆豆腐"]
# prices = (38, 26)

# pairs = []
# for dish, price in zip(dishes, prices):
#     pairs.append(f"{dish}-{price}")
# print(pairs)

# for no, dish in enumerate(dishes, 1):
#     print(no, dish)

# d = {}
# i = 0
# while i < len(dishes):
#     if prices[i] > 20:
#         d[dishes[i]] = prices[i]
#     i += 1
# print(len(d))
# print(d.get("宫保鸡丁"))
# print(d.get("回锅肉", "今日无货"))









staff = [
    {"id": 100237, "name": "周建军", "sex": "男", "age": 35, "city": "四川省 成都市", "phone": "13801234567"},
    {"id": 205481, "name": "吴丽华", "sex": "女", "age": 28, "city": "浙江省 杭州市", "phone": "15923456789"},
    {"id": 309712, "name": "孙志强", "sex": "男", "age": 42, "city": "山东省 济南市", "phone": "18634567890"},
    {"id": 415836, "name": "李雪梅", "sex": "女", "age": 31, "city": "江苏省 南京市", "phone": "17745678901"},
    {"id": 520318, "name": "陈国栋", "sex": "男", "age": 38, "city": "广东省 广州市", "phone": "13556789012"},
    {"id": 601942, "name": "王秀兰", "sex": "女", "age": 44, "city": "河南省 郑州市", "phone": "15867890123"},
    {"id": 714728, "name": "周敏", "sex": "女", "age": 26, "city": "湖北省 武汉市", "phone": "13678901234"},
    {"id": 826503, "name": "郑涛", "sex": "男", "age": 29, "city": "福建省 福州市", "phone": "18890123456"},
    {"id": 937215, "name": "何静", "sex": "女", "age": 33, "city": "湖南省 长沙市", "phone": "15601237893"},
    {"id": 104836, "name": "罗建国", "sex": "男", "age": 45, "city": "陕西省 西安市", "phone": "13912345678"},
    {"id": 215940, "name": "高芳", "sex": "女", "age": 24, "city": "四川省 绵阳市", "phone": "15023456781"},
    {"id": 327164, "name": "林伟", "sex": "男", "age": 36, "city": "安徽省 合肥市", "phone": "18734567892"},
    {"id": 438579, "name": "黄丽", "sex": "女", "age": 27, "city": "江西省 南昌市", "phone": "13645678933"},
    {"id": 541690, "name": "张勇", "sex": "男", "age": 41, "city": "辽宁省 沈阳市", "phone": "15956789012"},
    {"id": 652873, "name": "徐桂英", "sex": "女", "age": 43, "city": "黑龙江省 哈尔滨市", "phone": "13867890123"},
    {"id": 763915, "name": "周涛", "sex": "男", "age": 30, "city": "河北省 石家庄市", "phone": "18678901273"},
    {"id": 874620, "name": "谢婷", "sex": "女", "age": 22, "city": "云南省 昆明市", "phone": "15789012346"},
    {"id": 985134, "name": "马超", "sex": "男", "age": 34, "city": "贵州省 贵阳市", "phone": "13501234568"},
    {"id": 109257, "name": "唐秀英", "sex": "女", "age": 39, "city": "广西壮族自治区 南宁市", "phone": "15812345673"},
    {"id": 210348, "name": "冯军", "sex": "男", "age": 25, "city": "山西省 太原市", "phone": "18623456789"},
    {"id": 321569, "name": "曹丽华", "sex": "女", "age": 37, "city": "吉林省 长春市", "phone": "13734567890"},
    {"id": 432680, "name": "邓强", "sex": "男", "age": 28, "city": "重庆市 重庆市", "phone": "15945678901"},
    {"id": 543791, "name": "萧芳", "sex": "女", "age": 26, "city": "甘肃省 兰州市", "phone": "15856789023"},
    {"id": 654802, "name": "董伟", "sex": "男", "age": 33, "city": "青海省 西宁市", "phone": "13567890124"},
    {"id": 765913, "name": "程娜", "sex": "女", "age": 29, "city": "海南省 海口市", "phone": "18678901235"},
    {"id": 876024, "name": "宋磊", "sex": "男", "age": 36, "city": "内蒙古自治区 呼和浩特市", "phone": "17890123456"},
    {"id": 987135, "name": "石秀珍", "sex": "女", "age": 41, "city": "新疆维吾尔自治区 乌鲁木齐市", "phone": "13690123457"},
    {"id": 108246, "name": "姚刚", "sex": "男", "age": 27, "city": "宁夏回族自治区 银川市", "phone": "18901234563"},
    {"id": 219357, "name": "潘淑华", "sex": "女", "age": 34, "city": "西藏自治区 拉萨市", "phone": "15112345670"},
    {"id": 320468, "name": "江海", "sex": "男", "age": 39, "city": "天津市 天津市", "phone": "13623456788"},
    {"id": 431579, "name": "段鹏", "sex": "男", "age": 32, "city": "北京市 北京市", "phone": "15834567891"},
    {"id": 542680, "name": "贺晓燕", "sex": "女", "age": 23, "city": "上海市 上海市", "phone": "18745678902"},
    {"id": 653791, "name": "侯亮", "sex": "男", "age": 36, "city": "四川省 泸州市", "phone": "13556789023"},
    {"id": 764802, "name": "白春梅", "sex": "女", "age": 38, "city": "广东省 佛山市", "phone": "15667890134"},
    {"id": 875913, "name": "邹成", "sex": "男", "age": 44, "city": "湖北省 宜昌市", "phone": "17878901245"},
    {"id": 986024, "name": "龙婷", "sex": "女", "age": 25, "city": "浙江省 宁波市", "phone": "13689012356"},
    {"id": 109135, "name": "范志伟", "sex": "男", "age": 31, "city": "江苏省 苏州市", "phone": "15990123467"},
    {"id": 210246, "name": "雷小雨", "sex": "女", "age": 29, "city": "福建省 厦门市", "phone": "18701234578"},
    {"id": 321357, "name": "钟华", "sex": "男", "age": 37, "city": "山东省 青岛市", "phone": "13612345689"},
    {"id": 432468, "name": "汪桂芳", "sex": "女", "age": 42, "city": "河南省 洛阳市", "phone": "15823456790"},
    {"id": 543579, "name": "丁一鸣", "sex": "男", "age": 26, "city": "湖南省 株洲市", "phone": "18934567801"},
    {"id": 654680, "name": "阳丽", "sex": "女", "age": 33, "city": "安徽省 芜湖市", "phone": "15745678912"},
    {"id": 765791, "name": "傅国强", "sex": "男", "age": 44, "city": "江西省 九江市", "phone": "13156789023"},
    {"id": 876802, "name": "周艳", "sex": "女", "age": 27, "city": "辽宁省 大连市", "phone": "18567890134"},
    {"id": 987913, "name": "覃敏", "sex": "女", "age": 36, "city": "陕西省 宝鸡市", "phone": "15378901245"},
    {"id": 108024, "name": "龚浩", "sex": "男", "age": 23, "city": "贵州省 遵义市", "phone": "18689012356"},
    {"id": 219135, "name": "汤圆圆", "sex": "女", "age": 30, "city": "云南省 大理州", "phone": "13590123467"},
    {"id": 320246, "name": "邵伟杰", "sex": "男", "age": 35, "city": "广西壮族自治区 桂林市", "phone": "15801234578"},
    {"id": 431357, "name": "秦淑珍", "sex": "女", "age": 41, "city": "甘肃省 天水市", "phone": "13612345689"},
    {"id": 542468, "name": "曾超", "sex": "男", "age": 28, "city": "青海省 海东市", "phone": "18723456790"},
    {"id": 653579, "name": "兰海燕", "sex": "女", "age": 26, "city": "海南省 三亚市", "phone": "15534567801"},
    {"id": 764680, "name": "白俊峰", "sex": "男", "age": 39, "city": "内蒙古自治区 包头市", "phone": "13145678912"},
    {"id": 875791, "name": "温丽娟", "sex": "女", "age": 35, "city": "新疆维吾尔自治区 喀什地区", "phone": "15656789023"},
    {"id": 986802, "name": "岑龙", "sex": "男", "age": 24, "city": "宁夏回族自治区 石嘴山市", "phone": "18867890134"},
    {"id": 107913, "name": "全红梅", "sex": "女", "age": 32, "city": "西藏自治区 日喀则市", "phone": "13478901245"},
    {"id": 218024, "name": "骆天宇", "sex": "男", "age": 30, "city": "北京市 北京市", "phone": "15689012356"},
    {"id": 329135, "name": "阮诗涵", "sex": "女", "age": 22, "city": "上海市 上海市", "phone": "18790123467"},
    {"id": 430246, "name": "凌志远", "sex": "男", "age": 45, "city": "江苏省 无锡市", "phone": "13301234578"},
    {"id": 541357, "name": "覃玉婷", "sex": "女", "age": 28, "city": "浙江省 温州市", "phone": "15512345689"},
    {"id": 652468, "name": "蒲剑锋", "sex": "男", "age": 33, "city": "湖北省 襄阳市", "phone": "18623456790"},
]

"""任务清单：
1. 遍历 staff 列表，用 f-string 输出每位员工的姓名和年龄，格式为 姓名: xxx, 年龄: xx
2. 创建一个新列表 female_staff，装下所有性别为"女"的员工（即 sex 键的值为 "女"）
3. 创建一个新列表 young_female，装下所有年龄小于 30 岁的女员工
4. 创建一个新列表 zhou_staff，装下所有姓"周"的员工（提示：name[0] 可以取出姓名的第一个字）
5. 创建一个新列表 phone_tail_3，装下所有手机号尾号是 "3" 的员工（提示：字符串支持负索引，phone[-1] 取最后一个字符）
6. 创建一个新列表 all_names，装下所有员工的姓名
7. 创建一个新列表 female_names，装下所有女员工的姓名
8. 创建一个新列表 female_contacts，其中每个元素是一个字典，只保留 name 和 phone 两个键，且只收录女员工
9. 计算并打印全体员工的年龄总和
10. 计算并打印全体员工的平均年龄（保留两位小数，用 f-string 格式化）
11. 创建一个字典 result，包含两个键："names" 对应所有员工姓名组成的列表，"ages" 对应所有员工年龄组成的列表
12. 找到 id 为 520318 的员工，打印其姓名和手机号。如果找不到，打印 "查无此人"
13. 判断员工中是否存在年龄大于 40 岁的男员工。如果存在，打印 True 并输出该员工的姓名；否则打印 False
14. 判断是否所有女员工的年龄都在 40 岁以内（即没有超过 40 岁的女员工）。如果是，打印 True；否则打印 False"""
# list1 = []
# name = ""
# age = 0
# for i in staff:
#     for key, value in i.items():
#         if key == "name":
#             name = value
#         if key == "age":
#             age = value
#     print(f"姓名: {name}, 年龄: {age}")

female_staff = []
for i in staff:
    if i["sex"] == "女":
        female_staff.append(i)
        print(f"姓名: {i['name']}, 年龄: {i['age']}")