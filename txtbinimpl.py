#==============================================================================
# TxtBin - Binary Decoder
# Copyright 2023 Takashi Harano
# Released under the MIT License
#==============================================================================
import sys
import os

ROOT_PATH = '../'

sys.path.append(os.path.join(os.path.dirname(__file__), ROOT_PATH))
sys.path.append(os.path.join(os.path.dirname(__file__), ROOT_PATH + 'libs'))
import util
import bsb64
import xb64
import appconfig

util.append_system_path(__file__, ROOT_PATH + '/websys')
try:
    import websys
except:
    pass

DEFAULT_FILE_NAME = 'a'
MAX_SIZE = 20 * 1024 * 1024
app_permission_name = appconfig.app_permission_name

FILETYPES = {
    'accdb': {'head': '00 01 00 00 53 74 61 6E 64 61 72 64 20 41 43 45 20 44 42', 'mime': 'application/msaccess', 'ext': 'accdb'},
    'avif': {'head': 'xx xx xx xx 66 74 79 70 61 76 69 66', 'mime': 'image/avif', 'ext': 'avif'},
    'bmp': {'head': '42 4D', 'mime': 'image/bmp', 'ext': 'bmp'},
    'cab': {'head': '4D 53 43 46 00 00 00 00', 'mime': 'application/vnd.ms-cab-compressed', 'ext': 'cab'},
    'class': {'head': 'CA FE BA BE', 'mime': 'application/octet-stream', 'ext': 'class'},
    'cur': {'head': '00 00 02', 'mime': 'image/vnd.microsoft.icon', 'ext': 'cur'},
    'elf': {'name': 'ELF', 'head': '7F 45 4C 46', 'mime': 'application/octet-stream', 'ext': 'o'},
    'eps': {'head': 'C5 D0 D3 C6', 'mime': 'application/postscript', 'ext': 'eps'},
    'exe': {'head': '4D 5A', 'mime': 'application/x-msdownload', 'ext': 'exe'},
    'gif': {'head': '47 49 46 38', 'mime': 'image/gif', 'ext': 'gif'},
    'gz': {'head': '1F 8B', 'mime': 'application/gzip', 'ext': 'gz'},
    'html': {'head': '3C 21 44 4F 43 54 59 50 45 20 68 74 6D 6C', 'mime': 'text/html', 'ext': 'html'},
    'ico': {'head': '00 00 01', 'mime': 'image/x-icon', 'ext': 'ico'},
    'jpg': {'head': 'FF D8', 'mime': 'image/jpeg', 'ext': 'jpg'},
    'lzh': {'head': 'xx xx 2D 6C 68 xx 2D', 'mime': 'application/octet-stream', 'ext': 'lzh'},
    'mid': {'head': '4D 54 68 64', 'mime': 'audio/midi', 'ext': 'mid', 'nopreview': 1},
    'mov': {'head': 'xx xx xx xx 6D 6F 6F 76', 'mime': 'video/quicktime', 'ext': 'mov'},
    'mp3': {'head': ['FF F2', 'FF F3', 'FF FA', 'FF FB', '49 44 33'], 'mime': 'audio/mpeg', 'ext': 'mp3'},
    'mp4': {'head': ['xx xx xx xx 66 74 79 70 6D 70 34', 'xx xx xx xx 66 74 79 70 69 73 6F 6D'], 'mime': 'video/mp4', 'ext': 'mp4'},
    'mpg': {'head': '00 00 01 BA', 'mime': 'video/mpeg', 'ext': 'mpg', 'nopreview': 1},
    'ole2': {'name': 'OLE2', 'head': 'D0 CF 11 E0 A1 B1 1A E1', 'mime': 'application/octet-stream', 'ext': 'office'},
    'pdf': {'head': '25 50 44 46 2D', 'mime': 'application/pdf', 'ext': 'pdf'},
    'png': {'head': '89 50 4E 47 0D 0A 1A 0A 00', 'mime': 'image/png', 'ext': 'png'},
    'svg': {'head': '3C 73 76 67 20', 'mime': 'image/svg+xml', 'ext': 'svg'},
    'txt_utf8_bom': {'head': 'EF BB BF', 'mime': 'text/plain', 'ext': 'txt', 'encoding': 'utf8_bom'},
    'txt_utf16be_bom': {'head': 'FE FF', 'mime': 'text/plain', 'ext': 'txt', 'encoding': 'utf16be_bom'},
    'txt_utf16le_bom': {'head': 'FF FE', 'mime': 'text/plain', 'ext': 'txt', 'encoding': 'utf16le_bom'},
    'wav': {'head': '52 49 46 46 xx xx xx xx 57 41 56 45 66 6D 74', 'mime': 'audio/wav', 'ext': 'wav'},
    'webp': {'head': '52 49 46 46 xx xx xx xx 57 45 42 50', 'mime': 'image/webp', 'ext': 'webp'},
    'xml': {'head': '3C 3F 78 6D 6C 20', 'mime': 'text/xml', 'ext': 'xml'},
    'zip': {'head': ['50 4B 03 04', '50 4B 05 06'], 'mime': 'application/x-zip-compressed', 'ext': 'zip'},
    'xlsx': {'hexptn': '77 6F 72 6B 62 6F 6F 6B 2E 78 6D 6C', 'mime': 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet', 'ext': 'xlsx', 'supertype': 'zip'},
    'docx': {'hexptn': '77 6F 72 64 2F 64 6F 63 75 6D 65 6E 74 2E 78 6D 6C', 'mime': 'application/vnd.openxmlformats-officedocument.wordprocessingml.document', 'ext': 'docx', 'supertype': 'zip'},
    'pptx': {'hexptn': '70 70 74 2F 70 72 65 73 65 6E 74 61 74 69 6F 6E 2E 78 6D 6C', 'mime': 'application/vnd.openxmlformats-officedocument.presentationml.presentation', 'ext': 'pptx', 'supertype': 'zip'},
    'war': {'hexptn': '57 45 42 2D 49 4E 46 2F', 'mime': 'application/x-zip', 'ext': 'war', 'supertype': 'zip'},
    'jar': {'hexptn': '4D 45 54 41 2D 49 4E 46 2F', 'mime': 'application/java-archive', 'ext': 'jar', 'supertype': 'zip'}
}

def deccode_and_send_file(mode, s, filename):
    func_name = 'dec_' + mode
    fn = None
    g = globals()
    if func_name in g:
        fn = g[func_name]

    try:
        b = fn(s)
        ftype = get_file_type(b)
        ext = ftype['ext']
        if filename == '':
            filename = DEFAULT_FILE_NAME + '.' + ext

    except Exception as e:
        txt = 'ERROR: mode=' + mode + '\n' + str(e)
        b = txt.encode()
        filename='error.txt'

    size = len(b)
    if MAX_SIZE > 0 and size > MAX_SIZE:
        txt = 'ERROR: size=' + str(size) + ' / MAX_SIZE=' + str(MAX_SIZE)
        b = txt.encode()
        filename='error.txt'

    now = util.now()
    timestamp = str(now).split('.')
    etag = timestamp[0] + '.' + (timestamp[1] + '00000')[:6]

    util.send_as_file(b, filename=filename, etag=etag)

def send_error_response(info=None):
    text = 'ERROR'
    if info is not None:
        text += ':' + info
    util.send_response(text)

def extract_bintext_part(mode, s):
    lines = util.text2list(s)
    raw = s.strip().replace('+', ' ')

    if len(lines) < 2:
        return raw

    header = lines[0]
    is_dump_header = util.match(header.lower(), r'^\s*(?:address\s+)?\+0\s*\+1')
    if not is_dump_header:
        return raw

    separator = lines[1].strip()
    is_separator = util.match(separator, r'^-+$')
    if not is_separator:
        return raw

    if mode == 'bin':
        unit = 8
    elif mode == 'dec':
        unit = 3
    else:
        unit = 2

    offset = 1 if mode == 'dec' else 0
    hex_digits = '0123456789ABCDEF'
    positions = []

    for i in range(16):
        column = '+' + hex_digits[i]
        p = header.find(column)
        if p < 0:
            return raw
        positions.append(p - offset)

    result = ''
    for i in range(2, len(lines)):
        line = lines[i]
        for j in range(16):
            p = positions[j]
            value = line[p:p + unit].strip()
            if value != '':
                result += value + ' '
        result += '\n'

    return result.strip()

def dec_txt(s):
    return s.encode()

def dec_bin(s):
    s = extract_bintext_part('bin', s)
    s = util.remove_space_newline(s)
    s = util.replace(s, '%', '')
    b = util.bin2bytes(s)
    return b

def dec_dec(s):
    s = extract_bintext_part('dec', s)
    s = util.replace(s, '%', '')
    s = util.replace(s, r'[ \t\r\n]+', ' ').strip(' ')
    b = bytearray()
    if s == '':
        return b
    a = s.split(' ')
    for i in range(len(a)):
        v = int(a[i])
        b.append(v)
    return b

def dec_hex(s):
    s = extract_bintext_part('hex', s)
    s = util.remove_space_newline(s)
    s = util.replace(s, '%', '')
    b = util.hex2bytes(s)
    return b

def dec_b64(s):
    s = util.remove_space_newline(s)
    if s.startswith('data:'):
        p = s.find(',')
        if p > 0:
            s = s[(p + 1):]
    b = util.decode_base64(s, bin=True)
    return b

def dec_bsb64(s):
    s, notation_n = parse_transform_notation('bsb64', s)
    if notation_n is None:
        n = util.get_request_param_as_int('key', 1)
    else:
        v = notation_n.strip()
        if not v or not all('0' <= c <= '9' for c in v):
            raise ValueError('Invalid BSB64 N: ' + notation_n)
        n = int(v[-3:])
    s = util.remove_space_newline(s)
    if s.startswith('data:'):
        p = s.find(',')
        if p > 0:
            s = s[(p + 1):]
    b = bsb64.decode(s, n)
    return b

def dec_xb64(s):
    s, notation_key = parse_transform_notation('xb64', s)
    key = notation_key if notation_key is not None else util.get_request_param('key', '')
    s = util.remove_space_newline(s)
    if s.startswith('data:'):
        p = s.find(',')
        if p > 0:
            s = s[(p + 1):]
    b = xb64.decode(s, key)
    return b

def parse_transform_notation(mode, s):
    w = s.lstrip()
    prefix = mode + ':'
    if not w.startswith(prefix):
        return s, None

    body = w[len(prefix):]
    payload, sep, param = body.partition('#')
    return payload, param.rstrip('\r\n') if sep else None

def get_file_type(b):
    tp = {
        'mime': 'text/plain',
        'ext': 'txt'
    }
    mime = 'text/plain'
    ext = 'txt'
    for k in FILETYPES:
        ftype = FILETYPES[k]
        if 'head' not in ftype:
            continue

        if _has_binary_pattern(b, 0, ftype['head']):
            tp = ftype
            break

    if tp['mime'] == 'application/x-zip-compressed' and not _has_binary_pattern(b, 0, '50 4B 05 06'):
        w = get_zip_content_type(b)
        if w is not None:
            tp = w

    return tp

def has_binary_pattern(buf, binptn):
    ptn = binptn.split(' ')
    if len(buf) < len(ptn):
        return False

    for i in range(len(buf) - len(ptn) + 1):
        if _has_binary_pattern(buf, i, binptn):
            return True

    return False

def _has_binary_pattern(buf, pos, binptn):
    if util.typename(binptn) == 'list':
        for i in range(len(binptn)):
            if __has_binary_pattern(buf, pos, binptn[i]):
                return True
    else:
        return __has_binary_pattern(buf, pos, binptn)
    return False

def __has_binary_pattern(buf, pos, binptn):
    ptn = binptn.split(' ')
    if pos < 0 or pos + len(ptn) > len(buf):
        return False
    for i in range(len(ptn)):
        hex = ptn[i]
        if hex == 'xx':
            continue
        v = int('0x' + hex, 16)
        if v != buf[i + pos]:
            return False
    return True

def get_zip_content_type(buf):
    for k in FILETYPES:
        ftype = FILETYPES[k]
        if not 'hexptn' in ftype:
            continue
        if ftype['supertype'] == 'zip':
            if has_binary_pattern(buf, ftype['hexptn']):
                return ftype
    return None

def main():
    context = None
    if 'websys' in sys.modules:
        context = websys.on_access()

    m = util.get_request_param('mode', '')
    s = util.get_request_param('src', '')
    n = util.get_request_param('filename', '')

    if appconfig.auth_required:
        if context is not None and context.is_authenticated() and (app_permission_name == '' or context.has_permission(app_permission_name)):
            deccode_and_send_file(m, s, n)
        else:
            send_error_response('FORBIDDEN')
    else:
        deccode_and_send_file(m, s, n)
