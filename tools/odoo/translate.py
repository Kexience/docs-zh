#!/usr/bin/env python3
import json, os, re, sys, time, threading, urllib.request
from concurrent.futures import ThreadPoolExecutor

SCR = '/opt/data/cache/scratch'
W = SCR + '/.work'
KEY = None
for line in open('/opt/data/.env', encoding='utf-8'):
    if line.startswith('HERMES_CUSTOM_192_168_25_165_3425_API_KEY='):
        KEY = line.split('=', 1)[1].strip().strip('"').strip("'")
BASE = 'http://192.168.25.165:3425/v1/chat/completions'
MODEL = os.environ.get('TR_MODEL', 'opencode-go/muse-spark-1.3-contributor')

SYS = """你是 Odoo 19.0 官方开发者文档的专业译者。把用户给出的 Markdown 片段完整译成简体中文。

硬性规则：
1. 逐句完整翻译，禁止省略、概括、合并段落、增补原文没有的内容。
2. 保留 Markdown 结构：标题 # 层级、列表符号与缩进、表格、引用 > 与原有顺序全部保持。
3. 形如 @@CODE_12@@ 的占位符必须原样保留并且单独占一行；不得改数字、删除或翻译。
4. <a id="..."></a> 锚点行原样保留。
5. 链接 [文字](路径#片段)：只译文字，路径与 #片段 原样不动。图片 ![alt](url) 只译 alt。
6. 反引号 `...` 内的标识符、签名、参数、文件路径一律不译。
7. 术语统一：model 模型、record 记录、recordset 记录集、field 字段、view 视图、action 动作、module 模块、controller 控制器、route 路由、template 模板、registry 注册表、manifest 清单文件、asset bundle 资源包、wizard 向导、constraint 约束、computed field 计算字段、domain 域、chatter 消息栏、kanban 看板、pivot 透视表、list view 列表视图、form view 表单视图、search view 搜索视图、patch 补丁、hook 钩子、service 服务、component 组件、backend 后端、frontend 前端、upgrade 升级、migration 迁移、localization 本地化、invoice 发票、tax 税、partner 业务伙伴、report 报表、test 测试、addon 附加模块。
8. 中文使用全角标点，中英文之间不加多余空格。
9. 只输出译文本身，不要加代码围栏包裹、不要任何前言或说明。"""


def call(text, tries=4):
    body = json.dumps({
        'model': MODEL,
        'messages': [{'role': 'system', 'content': SYS}, {'role': 'user', 'content': text}],
        'temperature': 0.2,
    }).encode()
    last = None
    for t in range(tries):
        try:
            req = urllib.request.Request(BASE, data=body, headers={
                'Content-Type': 'application/json', 'Authorization': 'Bearer ' + KEY})
            r = json.load(urllib.request.urlopen(req, timeout=600))
            out = r['choices'][0]['message']['content']
            if out and len(out) > 20:
                return out
            last = 'empty'
        except Exception as e:
            last = '%s: %s' % (type(e).__name__, e)
            time.sleep(3 * (t + 1))
    raise RuntimeError(last)


def strip_fence(s):
    s = s.strip()
    if s.startswith('```'):
        lines = s.split('\n')
        if lines[0].startswith('```') and lines[-1].strip() == '```':
            return '\n'.join(lines[1:-1])
    return s


def do(unit, log):
    src = open(os.path.join(W, 'parts', unit + '.md'), encoding='utf-8').read()
    dst = os.path.join(W, 'zh', unit + '.md')
    if os.path.exists(dst) and os.path.getsize(dst) > 20:
        return 'skip'
    out = strip_fence(call(src))
    tmp = dst + '.tmp'
    open(tmp, 'w', encoding='utf-8').write(out.rstrip() + '\n')
    os.replace(tmp, dst)
    return 'ok %d' % len(out)


def main():
    units = [u['unit'] for u in json.load(open(SCR + '/units.json'))]
    only = sys.argv[1:]
    if only:
        units = [u for u in units if any(u.startswith(o) for o in only)]
    units = [u for u in units if os.path.exists(os.path.join(W, 'parts', u + '.md'))]
    units.sort(key=lambda u: -os.path.getsize(os.path.join(W, 'parts', u + '.md')))
    os.makedirs(W + '/zh', exist_ok=True)
    lock = threading.Lock()
    done = [0, 0]

    def work(u):
        try:
            r = do(u, None)
        except Exception as e:
            r = 'FAIL %s' % e
        with lock:
            done[0] += 1
            if r.startswith('FAIL'):
                done[1] += 1
            print('%d/%d %s %s' % (done[0], len(units), u, r[:160]), flush=True)

    with ThreadPoolExecutor(int(os.environ.get('TR_THREADS', '5'))) as ex:
        list(ex.map(work, units))
    print('done total=%d fail=%d' % (len(units), done[1]))


if __name__ == '__main__':
    main()
