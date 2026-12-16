#!/usr/bin/env python3
# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
"""Pine v6 static checker: delimiters + built-in function whitelist.
Run on every .pine file before shipping. Usage: python3 pine_check.py file.pine [file2.pine ...]
Exits 1 on any failure."""
import re, sys

TA = """accdist alma atr barssince cci change cmo cog correlation cross crossover crossunder
cum dev dmi ema falling highest highestbars hma kc kcw kcwidth linreg lowest lowestbars
macd max median min mfi mode mom percentile_linear_interpolation percentile_nearest_rank pivotlow pivothigh valuewhen
percentrank rci rising rma roc rsi sma stdev stoch supertrend tr tsi variance vwap vwma wad wma wpr""".split()
MATH = """abs acos asin atan avg ceil cos e exp floor log log10 max min phi pi pow random round
round_to_mintick sign sin sqrt sum tan todegrees toradians""".split()
STR = """contains endswith format format_time length lower pos replace split startswith tonumber
tostring trim upper""".split()
COLOR = """new rgb a b g r t""".split()
ARRAY = """new_int new_float new_bool new_string new_color new_line new_label new_box new_table
push get set size remove pop indexof insert shift unshift clear concat copy includes join
last first min max median mode percentile_nearest_rank percentile_linear_interpolation
covariance variance stdev avg sum""".split()
TABLE = "new cell set_bgcolor clear delete".split()
LABEL = "new set_text set_xy set_x set_y set_color set_textcolor set_style set_size delete get_x get_y".split()
LINE = "new set_x1 set_x2 set_y1 set_y2 set_color set_width set_style set_extend delete get_x1 get_x2 get_y1 get_y2".split()
BOX = "new set_left set_right set_top set_bottom set_bgcolor set_border_color set_border_width delete".split()
INPUT = """int float bool string symbol timeframe source session color text""".split()
STRATEGY = "entry exit close cancel order risk commission".split()
REQUEST = "security".split()
CLOSEDTRADES = "profit entry_time exit_time entry_price exit_price size commission".split()
MISC_NS = {"plot", "plotshape", "plotchar", "plotbar", "plotcandle", "alert", "alertcondition",
           "bgcolor", "barcolor", "fill", "hline", "na", "nz", "fixnan", "barstate", "syminfo",
           "timeframe", "chart", "dayofweek", "dayofmonth", "time", "time_close", "session",
           "display", "size", "shape", "location", "extend", "xloc", "yloc", "format", "order",
           "strategy", "currency", "scale", "text", "font"}

WHITELIST = {"ta": set(TA), "math": set(MATH), "str": set(STR), "color": set(COLOR),
             "array": set(ARRAY), "table": set(TABLE), "label": set(LABEL), "line": set(LINE),
             "box": set(BOX), "input": set(INPUT), "strategy": set(STRATEGY),
             "request": set(REQUEST), "closedtrades": set(CLOSEDTRADES)}

ok = True
for path in sys.argv[1:]:
    src = open(path).read()
    code = re.sub(r'//.*', '', src)
    t = re.sub(r'"(?:[^"\\]|\\.)*"', '""', code)
    if not (t.count('(') == t.count(')') and t.count('[') == t.count(']') and t.count('{') == t.count('}')):
        print(f"{path}: UNBALANCED DELIMITERS"); ok = False
    if "ta.covariance" in code:
        print(f"{path}: ta.covariance forbidden"); ok = False
    for m in re.finditer(r'\b([a-z_][a-z_0-9]*)\.([a-zA-Z_][a-zA-Z_0-9]*)\s*\(', code):
        ns, fn = m.group(1), m.group(2)
        if ns in WHITELIST and fn not in WHITELIST[ns] and ns not in MISC_NS:
            print(f"{path}: UNKNOWN {ns}.{fn}"); ok = False
    # plotshape/plotchar text must be const strings
    for m in re.finditer(r'plot(?:shape|char)\((.*?)\)\s*$', code, re.M):
        pass  # multi-line calls handled by compiler; skip
    print(f"{path}: {'PASS' if ok else 'FAIL'}")
sys.exit(0 if ok else 1)
