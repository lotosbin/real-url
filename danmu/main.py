# 部分弹幕功能代码来自项目：https://github.com/IsoaSFlus/danmaku，感谢大佬
# 快手弹幕代码来源及思路：https://github.com/py-wuhao/ks_barrage，感谢大佬
# 仅抓取用户弹幕，不包括入场提醒、礼物赠送等。

import asyncio
import configparser
import os
from pathlib import Path
import danmaku


async def printer(q, room_name):
    while True:
        m = await q.get()
        if m['msg_type'] == 'danmaku':
            print(f'[{room_name}] {m["name"]}：{m["content"]}')


async def run_room(room_name, url):
    q = asyncio.Queue()
    dmc = danmaku.DanmakuClient(url, q)
    asyncio.create_task(printer(q, room_name))
    await dmc.start()


async def main():
    config_file = Path(__file__).parent / 'config.ini'

    if not config_file.exists():
        print(f"错误：配置文件 {config_file} 不存在")
        print("\n请创建 config.ini 文件，格式如下：")
        print("""
[rooms]
room1 = https://www.douyu.com/85894
room2 = https://live.bilibili.com/70155
room3 = https://live.kuaishou.com/u/jjworld126
        """)
        return

    config = configparser.ConfigParser()
    config.read(config_file, encoding='utf-8')

    if 'rooms' not in config:
        print("错误：配置文件中缺少 [rooms] 节点")
        return

    tasks = []
    for room_name, url in config['rooms'].items():
        if url.strip():
            print(f'开始监听房间：{room_name} - {url}')
            tasks.append(run_room(room_name, url.strip()))

    if tasks:
        print(f'\n共启动 {len(tasks)} 个直播间监听任务\n')
        await asyncio.gather(*tasks)
    else:
        print("错误：配置文件中没有有效的房间配置")


if __name__ == '__main__':
    asyncio.run(main())

# 虎牙直播：https://www.huya.com/11352915
# 斗鱼直播：https://www.douyu.com/85894
# B站直播：https://live.bilibili.com/70155
# 快手直播：https://live.kuaishou.com/u/jjworld126
# 火猫直播：
# 企鹅电竞：https://egame.qq.com/383204988
# 花椒直播：https://www.huajiao.com/l/303344861?qd=hu
# 映客直播：https://www.inke.cn/liveroom/index.html?uid=87493223&id=1593906372018299
# CC直播：https://cc.163.com/363936598/
# 酷狗直播：https://fanxing.kugou.com/1676290
# 战旗直播：
# 龙珠直播：http://star.longzhu.com/wsde135864219
# PPS奇秀直播：https://x.pps.tv/room/208337
# 搜狐千帆直播：https://qf.56.com/520208a
# 来疯直播：https://v.laifeng.com/656428
# LOOK直播：https://look.163.com/live?id=196257915
# AcFun直播：https://live.acfun.cn/live/23682490
# 艺气山直播：http://www.173.com/96
