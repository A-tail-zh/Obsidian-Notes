# 02 - Redis 安装配置与客户端

## 1. 安装 Redis

大多数企业基于 Linux 服务器部署项目，Redis 官方没有提供 Windows 版本的安装包，课程基于 CentOS 7 安装 Redis。

### 1.1 依赖库

Redis 基于 C 语言编写，首先安装 gcc 依赖：

```sh
yum install -y gcc tcl
```

### 1.2 上传安装包并解压

将 Redis 安装包上传到虚拟机（例如 `/usr/local/src` 目录）：

```sh
tar -xzf redis-6.2.6.tar.gz
cd redis-6.2.6
make && make install
```

默认安装路径：`/usr/local/bin`，包含以下可执行文件：
- `redis-cli`：命令行客户端
- `redis-server`：服务端启动脚本
- `redis-sentinel`：哨兵启动脚本

---

## 2. 启动方式

### 2.1 默认启动（前台）

```sh
redis-server
```

- 前台启动，阻塞整个会话窗口
- 窗口关闭或按 `CTRL + C` 则 Redis 停止
- **不推荐使用**

### 2.2 指定配置启动（后台）

先备份配置文件：

```sh
cp redis.conf redis.conf.bck
```

修改 `redis.conf` 配置：

```properties
# 允许访问的地址，默认127.0.0.1只在本地访问，修改为0.0.0.0即可任意IP访问（生产环境不要设0.0.0.0）
bind 0.0.0.0
# 守护进程，修改为yes后即可后台运行
daemonize yes 
# 密码，设置后访问Redis必须输入密码
requirepass 123321
```

其他常见配置：

```properties
# 监听端口
port 6379
# 工作目录，日志、持久化等文件保存位置
dir .
# 数据库数量，默认16个库（0~15），设置为1时只使用1个库
databases 1
# 最大内存
maxmemory 512mb
# 日志文件
logfile "redis.log"
```

启动与停止：

```sh
# 进入安装目录启动
cd /usr/local/src/redis-6.2.6
redis-server redis.conf

# 停止服务
redis-cli -u 123321 shutdown
```

### 2.3 开机自启

创建系统服务文件：

```sh
vi /etc/systemd/system/redis.service
```

内容：

```ini
[Unit]
Description=redis-server
After=network.target

[Service]
Type=forking
ExecStart=/usr/local/bin/redis-server /usr/local/src/redis-6.2.6/redis.conf
PrivateTmp=true

[Install]
WantedBy=multi-user.target
```

重载并操作：

```sh
systemctl daemon-reload

# 启动/停止/重启/查看状态
systemctl start redis
systemctl stop redis
systemctl restart redis
systemctl status redis

# 开机自启
systemctl enable redis
```

---

## 3. Redis 客户端

### 3.1 命令行客户端（redis-cli）

```sh
redis-cli [options] [commands]
```

常见 options：
- `-h 127.0.0.1`：指定 IP 地址，默认 127.0.0.1
- `-p 6379`：指定端口，默认 6379
- `-a 123321`：指定访问密码

常用命令：
- `ping`：心跳测试，返回 `pong`
- 不指定 command 时进入交互控制台

### 3.2 图形化桌面客户端

- **RedisDesktopManager**：GitHub 上的开源图形化客户端
  - 源码地址：https://github.com/uglide/RedisDesktopManager
  - Windows 安装包：https://github.com/lework/RedisDesktopManager-Windows/releases
- Redis 默认有 16 个仓库（编号 0~15），可通过 `select` 命令选择：

```sh
select 0
```

---

## 4. 项目结构（黑马点评）

课程使用"黑马点评"项目进行实战演练，涉及的表有：

| 表名 | 说明 |
|------|------|
| tb_user | 用户表 |
| tb_user_info | 用户详情表 |
| tb_shop | 商户信息表 |
| tb_shop_type | 商户类型表 |
| tb_blog | 用户日记表（达人探店日记） |
| tb_follow | 用户关注表 |
| tb_voucher | 优惠券表 |
| tb_voucher_order | 优惠券的订单表 |

项目技术栈：SpringBoot + MySQL + Redis，前端基于 nginx 部署。
