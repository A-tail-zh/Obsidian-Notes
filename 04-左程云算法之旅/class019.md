# Class 019 - ACM风格输入输出

## 课程主旨

讲解算法笔试中**ACM风格的输入输出处理**，包括填函数风格、静态空间复用、按行读取、Kattio类及FastReader/FastWriter。

## 知识点

### 1. 填函数风格（Code01）

直接实现指定方法，平台自动调用。适合LeetCode、牛客网核心代码模式。

### 2. ACM风格 - 动态空间（Code02）

```java
BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
StreamTokenizer in = new StreamTokenizer(br);
PrintWriter out = new PrintWriter(new OutputStreamWriter(System.out));
while (in.nextToken() != StreamTokenizer.TT_EOF) {
    // 读数据、处理、输出
}
out.flush(); out.close(); br.close();
```

### 3. ACM风格 - 静态空间（Code03，推荐）

所有数组提前申请最大空间，**不停复用**，避免反复GC。

```java
public static int MAXN = 201;
public static int[][] mat = new int[MAXN][MAXM];
public static int[] arr = new int[MAXM];
// 用 n, m 规定边界，用 Arrays.fill 清零需要部分
```

### 4. 按行读取（Code04）

当不确定数据规模时，使用 `readLine()` 读取整行后自己 `split`。

### 5. Kattio类（Code05）

**使用场景**：StreamTokenizer 无法正确读取某些数据时。
- 大long可能读错：`131237128371723187`
- 科学计数法double可能读错：`5.6920E+0001`
- 需要逐个读取字符串

**注意**：Kattio效率不如StreamTokenizer，仅在必要时使用。

### 6. FastReader/FastWriter（Code06）

手动实现字节级快读快写，速度极快。底层自己处理字节buf，无对象开销。

## 左程云心法要点

1. **静态空间复用是笔试最优方案**：提前申请最大空间，避免动态分配和GC
2. **StreamTokenizer是Java最优IO方案**：效率高，仅在无法正确读取时换Kattio
3. **`Arrays.fill(arr, 0, m, 0)`**：部分清零，只清零用到的范围
4. **不同语言有对等的IO概念**：C++用scanf/printf，Java用StreamTokenizer/PrintWriter
5. **除了关注算法，一定确保IO处理正确**：很多笔试失败不是因为算法不对，而是IO没处理好

## 核心代码

```java
// 推荐的ACM风格模板（静态空间）
public static int MAXN = 100001;
public static int[] arr = new int[MAXN];
public static int n;

public static void main(String[] args) throws IOException {
    BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
    StreamTokenizer in = new StreamTokenizer(br);
    PrintWriter out = new PrintWriter(new OutputStreamWriter(System.out));
    while (in.nextToken() != StreamTokenizer.TT_EOF) {
        n = (int) in.nval;
        for (int i = 0; i < n; i++) {
            in.nextToken(); arr[i] = (int) in.nval;
        }
        out.println(solve());
    }
    out.flush(); out.close(); br.close();
}
```
