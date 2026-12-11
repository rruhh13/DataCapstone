import sqlite3
from pathlib import Path
import altair as alt
import pandas as pd
import streamlit as st

#database is built by load_database.py
DB_FILE = Path(__file__).resolve().parent.parent / "database" / "f1_safety_car.db"

#colors
INK = "#111111"
RED = "#c8102e"
GREY = "#55534d"
LINE = "#c9c5ba"
PAPER = "#fafaf7"

st.set_page_config(page_title="Safety Car Impact", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Anton&family=Barlow+Semi+Condensed:wght@400;500;600;700&display=swap');
html, body, p, div, span, label, input, button { font-family: 'Barlow Semi Condensed', 'Arial Narrow', Arial, sans-serif !important; }
.stApp { background: #fafaf7; }
header[data-testid="stHeader"] { background: transparent; }
.block-container { padding: 3rem 2.5rem 2rem 2.5rem; max-width: 1400px; }
.anton { font-family: 'Anton', Impact, sans-serif !important; font-weight: 400; }
.title { font-family: 'Anton', Impact, sans-serif !important; font-weight: 400; font-size: 52px; line-height: 1;
  text-transform: uppercase; margin: 0; padding: 14px 0 0 0; border-top: 8px solid #111; }
.title span { color: #c8102e; }
.title span, h2.sec, h2.sec span { font-family: 'Anton', Impact, sans-serif !important; font-weight: 400 !important; }
.title { color: #111; }
h2.sec { font-family: 'Anton', Impact, sans-serif !important; font-weight: 400; font-size: 30px; text-transform: uppercase;
  margin: 36px 0 12px 0; padding: 0; line-height: 1.1; }
.hero { background: #c8102e; color: #fafaf7; padding: 22px 26px; height: 100%; box-sizing: border-box;
  display: flex; flex-direction: column; justify-content: flex-end; min-height: 270px; }
.hero .big { font-family: 'Anton', Impact, sans-serif !important; font-size: 150px; line-height: 0.9; }
.hero .lab { font-size: 22px; font-weight: 600; }
.hero .sub { font-size: 16px; opacity: 0.9; }
.kgrid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); column-gap: 40px; }
.krow { display: flex; justify-content: space-between; align-items: baseline; border-bottom: 2px solid #111; padding: 12px 0; }
.krow .l { font-size: 19px; font-weight: 700; display: block; }
.krow .f { font-size: 15px; color: #55534d; display: block; }
.krow .v { font-family: 'Anton', Impact, sans-serif !important; font-size: 56px; line-height: 1; }
.cal { overflow-x: auto; }
.cal-row { display: grid; grid-template-columns: 64px repeat(24, minmax(0, 1fr)); gap: 4px; align-items: center; min-width: 640px; margin-bottom: 10px; }
.cal-year { font-family: 'Anton', Impact, sans-serif !important; font-size: 22px; }
.cal-cell { display: flex; justify-content: center; }
.dot0 { width: 16px; height: 16px; border-radius: 50%; border: 2px solid #c9c5ba; box-sizing: border-box; }
.dot { border-radius: 50%; background: #c8102e; color: #fafaf7; display: flex; align-items: center; justify-content: center; font-weight: 700; font-size: 13px; }
.legend { display: flex; gap: 18px; font-size: 15px; color: #55534d; align-items: center; margin-top: 4px; }
.hot { display: grid; grid-template-columns: 44px minmax(0, 1fr) auto; align-items: baseline; border-top: 1px solid #c9c5ba; padding: 5px 0; }
.hot .n { font-family: 'Anton', Impact, sans-serif !important; font-size: 22px; color: #c8102e; }
.hot .c { font-size: 20px; font-weight: 700; }
.hot .c small { font-weight: 500; font-size: 15px; color: #55534d; }
.hot .v { font-family: 'Anton', Impact, sans-serif !important; font-size: 24px; }
.cols { display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 14px; }
.col { display: grid; }
.col .top { display: flex; flex-direction: column; justify-content: flex-end; align-items: center; border-bottom: 2px solid #111; }
.col .bot { display: flex; flex-direction: column; justify-content: flex-start; align-items: center; }
.col .num { font-family: 'Anton', Impact, sans-serif !important; font-size: 24px; line-height: 1.2; }
.col .name { text-align: center; font-weight: 700; font-size: 17px; padding-top: 6px; }
.pit { display: grid; grid-template-columns: minmax(0, 1.2fr) repeat(2, minmax(0, 1fr)); align-items: center; border-bottom: 1px solid #c9c5ba; padding: 6px 0; }
.pit.head { border-bottom: 2px solid #111; font-size: 15px; font-weight: 700; color: #55534d; }
.pit .who { font-size: 22px; font-weight: 700; }
.pit .who small { font-size: 15px; font-weight: 500; color: #55534d; }
.pit .v { text-align: right; font-family: 'Anton', Impact, sans-serif !important; font-size: 60px; line-height: 1; }
.pit .h { text-align: right; }
.note { font-size: 15px; color: #55534d; margin-top: 8px; }
.list-row { display: grid; grid-template-columns: 40px 14px minmax(0, 1fr) auto; align-items: center; gap: 8px; border-top: 1px solid #c9c5ba; padding: 6px 0; }
.list-row .n { font-family: 'Anton', Impact, sans-serif !important; font-size: 22px; color: #c8102e; }
.list-row .sw { width: 12px; height: 12px; }
.list-row .c { font-size: 19px; font-weight: 700; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.list-row .c small { font-weight: 500; font-size: 14px; color: #55534d; }
.list-row .v { font-family: 'Anton', Impact, sans-serif !important; font-size: 24px; }
.stats { display: flex; flex-wrap: wrap; gap: 36px; border-top: 2px solid #111; border-bottom: 2px solid #111; padding: 10px 0; margin: 6px 0 14px 0; }
.stats div { display: flex; flex-direction: column; }
.stats .l { font-size: 15px; color: #55534d; font-weight: 600; }
.stats .v { font-family: 'Anton', Impact, sans-serif !important; font-size: 30px; line-height: 1.1; }
.stMultiSelect [data-baseweb="tag"] { background: #111 !important; border-radius: 16px !important; }
.stMultiSelect [data-baseweb="tag"] span { color: #fafaf7 !important; font-weight: 700; }
[data-baseweb="select"] > div, .stNumberInput input { background: transparent !important; border-color: #111 !important; }
label p { font-weight: 700 !important; font-size: 15px !important; color: #111 !important; }
.intro { font-size: 17px; color: #55534d; margin: 10px 0 0 0; max-width: 720px; }
.subt { font-size: 17px; color: #55534d; margin: -6px 0 12px 0; }
.hot .v small, .list-row .v small { font-family: 'Barlow Semi Condensed', Arial, sans-serif !important; font-size: 14px; color: #55534d; }
.sq { width: 14px; height: 14px; display: inline-block; }
[data-testid="stTab"] p, .stTabs [data-baseweb="tab"] p { font-family: 'Anton', Impact, sans-serif !important; font-size: 22px !important; text-transform: uppercase; }
[data-testid="stTab"] { padding: 6px 14px 6px 0; }
.foot { display: flex; justify-content: space-between; border-top: 8px solid #111; margin-top: 40px; padding-top: 10px; font-size: 15px; font-weight: 600; color: #55534d; }
</style>
""", unsafe_allow_html=True)


@st.cache_data
def query(sql, params=()):
    con = sqlite3.connect(DB_FILE)
    df = pd.read_sql(sql, con, params=params)
    con.close()
    return df


def html(text):
    st.markdown(text, unsafe_allow_html=True)


def signed(v, digits=2):
    #+0.80 or −0.50 with a real minus sign
    if v < 0:
        return "−" + f"{abs(v):.{digits}f}"
    return "+" + f"{v:.{digits}f}"


def ordinal(n):
    #turns 16 into 16th
    n = int(n)
    if n == 11 or n == 12 or n == 13:
        return str(n) + "th"
    last = n % 10
    if last == 1:
        return str(n) + "st"
    elif last == 2:
        return str(n) + "nd"
    elif last == 3:
        return str(n) + "rd"
    return str(n) + "th"


def value_color(v):
    if v < 0:
        return RED
    return INK


if not DB_FILE.exists():
    st.error("database not found, run load_database.py first")
    st.stop()

all_seasons = query("select distinct season from race order by season")["season"].tolist()

#header and filters
#empty middle column keeps the seasons box smaller
left, space, right = st.columns([2.2, 0.7, 1.1])
with left:
    html('<div class="title">Safety Car <span>Impact</span></div>')
    #short intro for people who dont watch f1
    intro = "When there is a crash or danger on track, a safety car comes out and every car has to slow down and line up behind it. That squeezes the gaps between drivers. Who does it help?"
    html(f'<p class="intro">{intro}</p>')
seasons = right.multiselect("Seasons", all_seasons, default=all_seasons)
#drivers need at least this many safety cars to show in the list
min_sc = 8

if len(seasons) == 0:
    st.warning("Pick at least one season")
    st.stop()

#one ? for each season so sqlite can fill them in
marks = "?"
for i in range(len(seasons) - 1):
    marks = marks + ",?"
picked = tuple(seasons)

#load everything for the picked seasons
races = query(f"select * from race where season in ({marks}) order by season, round", picked)
sc = query(f"""select s.*, r.season, r.circuit from sc_event s
               join race r on r.session_key = s.session_key
               where r.season in ({marks})""", picked)
imp = query(f"""select i.*, r.season, r.circuit, r.round, coalesce(c.team_colour, '#888888') as team_colour
                from driver_sc_impact i
                join race r on r.session_key = i.session_key
                left join team_color c on c.season = r.season and c.team = i.team
                where r.season in ({marks})""", picked)
elig = imp[imp["eligible"] == 1]

#numbers for the top
n_races = len(races)
races_with_sc = int((races["sc_count"] > 0).sum())
sc_rate = 100 * races_with_sc / n_races
restarts = sc[sc["end_type"] == "restart"]
leaders = elig[elig["position_before"] == 1]
new_leader = int((leaders["position_after"] != 1).sum())
changed = 0
if len(elig) > 0:
    changed = 100 * (elig["position_gain"] != 0).mean()

avg_min = 0
max_min = 0
if len(restarts) > 0:
    avg_min = restarts["duration_seconds"].mean() / 60
    max_min = restarts["duration_seconds"].max() / 60

held = 0
if len(leaders) > 0:
    held = 100 * (1 - new_leader / len(leaders))

if len(seasons) > 1:
    year_text = str(min(seasons)) + "–" + str(max(seasons))
else:
    year_text = str(seasons[0])

#three tabs so its not one long page
tab1, tab2, tab3 = st.tabs(["The basics", "Who benefits", "Replay a race"])

with tab1:
    st.write("")
    hero_col, kpi_col = st.columns([1, 1.65], gap="large")
    with hero_col:
        html(f'<div class="hero"><div class="big">{sc_rate:.0f}%</div>'
             f'<div class="lab">of races had a safety car</div>'
             f'<div class="sub">{races_with_sc} of {n_races} races</div></div>')
    with kpi_col:
        kpis = [
            ("Races", f"{n_races}", "all races, " + year_text),
            ("Safety cars", f"{len(sc)}", f"{len(sc) / n_races:.2f} per race on average"),
            ("Minutes per safety car", f"{avg_min:.1f}", f"on average, longest was {max_min:.1f}"),
            ("Drivers changed position", f"{changed:.0f}%", "once racing restarted"),
            ("Times the leader changed", f"{new_leader}", f"out of {len(leaders)} restarts"),
            ("Leader stayed in front", f"{held:.0f}%", "of the time"),
        ]
        rows = ""
        for label, value, foot in kpis:
            rows += (f'<div class="krow"><div><span class="l">{label}</span><span class="f">{foot}</span></div>'
                     f'<span class="v">{value}</span></div>')
        html(f'<div class="kgrid">{rows}</div>')

    #calendar and hotspots
    cal_col, hot_col = st.columns([1.9, 1], gap="large")
    with cal_col:
        html('<h2 class="sec">The season, race by race</h2>'
             '<p class="subt">Each dot is one race in the season. Red means the safety car came out, and the number is how many times.</p>')
        sizes = {1: 22, 2: 26, 3: 30}
        out = '<div class="cal">'
        for season in sorted(seasons, reverse=True):
            season_races = races[races["season"] == season].sort_values("round")
            out += f'<div class="cal-row"><span class="cal-year">{season}</span>'
            for r in season_races.itertuples():
                tip = f"Round {r.round}, {r.circuit}, {r.race_date}: {r.sc_count} safety cars"
                if r.sc_count == 0:
                    out += f'<span class="cal-cell" title="{tip}"><span class="dot0"></span></span>'
                else:
                    s = sizes[min(r.sc_count, 3)]
                    out += (f'<span class="cal-cell" title="{tip}"><span class="dot" '
                            f'style="width:{s}px;height:{s}px">{r.sc_count}</span></span>')
            out += "</div>"
        out += "</div>"
        out += ('<div class="legend"><span style="display:flex;gap:6px;align-items:center"><span class="dot0"></span>no safety car</span>'
                '<span style="display:flex;gap:6px;align-items:center"><span class="dot" style="width:16px;height:16px"></span>'
                'safety cars in that race</span></div>')
        html(out)

    with hot_col:
        html('<h2 class="sec">Tracks with the most safety cars</h2><p class="subt">Ranked by safety cars per race</p>')
        #races and safety cars at each circuit
        gps = races.groupby("circuit")["session_key"].count()
        scs = races.groupby("circuit")["sc_count"].sum()
        hot = pd.DataFrame({"gps": gps, "scs": scs}).reset_index()
        hot["per_race"] = hot["scs"] / hot["gps"]
        #with more than one season a single race is too small to rank
        if len(seasons) > 1:
            hot = hot[hot["gps"] >= 2]
        hot = hot.sort_values(["per_race", "gps"], ascending=False).head(8)
        out = ""
        for i, r in enumerate(hot.itertuples(), start=1):
            out += (f'<div class="hot"><span class="n">{i:02d}</span>'
                    f'<span class="c">{r.circuit} <small>{r.scs} safety cars in {r.gps} races</small></span>'
                    f'<span class="v">{r.per_race:.2f}<small> per race</small></span></div>')
        html(out)

with tab2:
    #running position and pit call
    pos_col, pit_col = st.columns(2, gap="large")
    with pos_col:
        html('<h2 class="sec">Drivers at the back gain the most</h2>'
             '<p class="subt">Average places gained or lost, grouped by where the driver was when the safety car came out</p>')
        bins = [0, 3, 6, 10, 15, 30]
        names = ["1st–3rd", "4th–6th", "7th–10th", "11th–15th", "16th or lower"]
        bands = elig.assign(band=pd.cut(elig["position_before"], bins, labels=names))
        bands = bands.groupby("band", observed=False)["position_gain"].mean()
        biggest = 1
        if bands.notna().any():
            biggest = bands.abs().max()
        #make the top and bottom areas only as tall as the bars need
        top_h = 34 + round(max(bands.max(), 0) / biggest * 200)
        bot_h = 34 + round(max(-bands.min(), 0) / biggest * 200)
        bar_scale = 200
        out = '<div class="cols">'
        for name in names:
            v = bands.get(name)
            if pd.isna(v):
                out += (f'<div class="col" style="grid-template-rows:{top_h}px {bot_h}px auto"><div class="top"></div>'
                        f'<div class="bot"></div><span class="name">{name}</span></div>')
                continue
            h = round(abs(v) / biggest * bar_scale)
            if v >= 0:
                top = f'<span class="num">{signed(v)}</span><span style="width:70%;height:{h}px;background:{INK}"></span>'
                bot = ""
            else:
                top = ""
                bot = f'<span style="width:70%;height:{h}px;background:{RED}"></span><span class="num" style="color:{RED}">{signed(v)}</span>'
            out += (f'<div class="col" style="grid-template-rows:{top_h}px {bot_h}px auto"><div class="top">{top}</div>'
                    f'<div class="bot">{bot}</div><span class="name">{name}</span></div>')
        out += "</div>"
        #legend so people know what the colors mean
        out += '<div class="legend">'
        out += f'<span style="display:flex;gap:6px;align-items:center"><span class="sq" style="background:{INK}"></span>gained places</span>'
        out += f'<span style="display:flex;gap:6px;align-items:center"><span class="sq" style="background:{RED}"></span>lost places</span>'
        out += '</div>'
        html(out)

    with pit_col:
        html('<h2 class="sec">Change tyres or stay out?</h2>'
             '<p class="subt">During a safety car, drivers can stop in the pits for fresh tyres and lose less time than usual. Was it worth it?</p>')
        fin = elig[(elig["race_status"] == "finished") & elig["finish_position"].notna()].copy()
        fin["final_gain"] = fin["position_before"] - fin["finish_position"]
        out = '<div class="pit head"><span></span><span class="h">When racing restarted</span><span class="h">At the finish</span></div>'
        for label, flag in [("Stayed out", 0), ("Changed tyres", 1)]:
            group = fin[fin["pitted_during_sc"] == flag]
            if len(group) == 0:
                continue
            a = group["position_gain"].mean()
            b = group["final_gain"].mean()
            out += (f'<div class="pit"><span class="who">{label} <small>{len(group)} drivers</small></span>'
                    f'<span class="v" style="color:{value_color(a)}">{signed(a)}</span>'
                    f'<span class="v" style="color:{value_color(b)}">{signed(b)}</span></div>')
        out += '<div class="note">Average places gained (+) or lost (−) compared to where they were when the safety car came out. Only drivers who finished the race.</div>'
        html(out)

    #drivers, constructors, biggest jumps
    d_col, t_col, b_col = st.columns(3, gap="large")

    #latest team color for each driver and team
    latest = elig.sort_values(["season", "round"])
    driver_color = latest.groupby("driver")["team_colour"].last()
    team_color = latest.groupby("team")["team_colour"].last()

    with d_col:
        html(f'<h2 class="sec">Drivers who gained the most</h2>'
             f'<p class="subt">Average places gained per safety car, drivers with at least {min_sc}</p>')
        drv = elig.groupby("driver")["position_gain"].agg(["count", "mean"]).reset_index()
        drv = drv[drv["count"] >= min_sc].sort_values("mean", ascending=False).head(10)
        out = ""
        for i, r in enumerate(drv.itertuples(), start=1):
            out += (f'<div class="list-row"><span class="n">{i:02d}</span>'
                    f'<span class="sw" style="background:{driver_color.get(r.driver, GREY)}"></span>'
                    f'<span class="c">{r.driver} <small>{r.count} safety cars</small></span>'
                    f'<span class="v" style="color:{value_color(r.mean)}">{signed(r.mean)}</span></div>')
        if out == "":
            out = f'<div class="note">no driver with {min_sc} or more safety cars</div>'
        html(out)

    with t_col:
        html('<h2 class="sec">Teams</h2><p class="subt">Average places gained per safety car</p>')
        tm = elig.groupby("team")["position_gain"].agg(["count", "mean"]).reset_index()
        tm = tm[tm["count"] >= 5].sort_values("mean", ascending=False).head(10)
        out = ""
        for i, r in enumerate(tm.itertuples(), start=1):
            out += (f'<div class="list-row"><span class="n">{i:02d}</span>'
                    f'<span class="sw" style="background:{team_color.get(r.team, GREY)}"></span>'
                    f'<span class="c">{r.team}</span>'
                    f'<span class="v" style="color:{value_color(r.mean)}">{signed(r.mean)}</span></div>')
        html(out)

    with b_col:
        html('<h2 class="sec">Biggest jumps</h2><p class="subt">Most places gained in a single safety car</p>')
        big = elig.sort_values(["position_gain", "position_before"], ascending=[False, False]).head(10)
        out = ""
        for i, r in enumerate(big.itertuples(), start=1):
            out += (f'<div class="list-row"><span class="n">{i:02d}</span>'
                    f'<span class="sw" style="background:{r.team_colour}"></span>'
                    f'<span class="c">{r.driver} <small>{r.circuit} {r.season}, {ordinal(r.position_before)} to {ordinal(r.position_after)}</small></span>'
                    f'<span class="v">{signed(r.position_gain, 0)}</span></div>')
        html(out)

with tab3:
    #restart replay
    html('<h2 class="sec">Replay one safety car</h2>'
         '<p class="subt">Pick a race to see where every driver was when the safety car came out and where they were after racing restarted</p>')
    sc_races = races[races["sc_count"] > 0]
    c1, c2, c3 = st.columns([0.7, 2, 1.1])
    season = c1.selectbox("Season", sorted(sc_races["season"].unique(), reverse=True))
    options = sc_races[sc_races["season"] == season].copy()
    options["label"] = "Round " + options["round"].astype(str) + ", " + options["circuit"]
    race_label = c2.selectbox("Race", options["label"])
    key = int(options.loc[options["label"] == race_label, "session_key"].iloc[0])

    events = sc[sc["session_key"] == key].sort_values("sc_event_number").copy()
    events["label"] = "Safety car " + events["sc_event_number"].astype(str) + ", lap " + events["deploy_lap"].astype(int).astype(str)
    sc_label = c3.selectbox("Safety car", events["label"])
    ev = events[events["label"] == sc_label].iloc[0]

    rows = imp[(imp["session_key"] == key) & (imp["sc_event_number"] == ev["sc_event_number"])]
    ok = rows.dropna(subset=["position_gain"]).copy()

    if ev["end_type"] == "restart":
        ended = "Racing restarted"
    elif ev["end_type"] == "red_flag":
        ended = "Race stopped"
    elif ev["end_type"] == "race_end":
        ended = "Race finished"
    else:
        ended = "Unknown"

    restart_lap = "None"
    if pd.notna(ev["restart_lap"]):
        restart_lap = "Lap " + str(int(ev["restart_lap"]))

    length = "None"
    if pd.notna(ev["duration_seconds"]):
        length = f"{ev['duration_seconds'] / 60:.1f} min"
    stats = [("Came out", f"Lap {int(ev['deploy_lap'])}"), ("Racing restarted", restart_lap), ("Lasted", length),
             ("How it ended", ended), ("Changed tyres", f"{int(rows['pitted_during_sc'].sum())} cars")]
    if len(ok) > 0:
        top = ok.sort_values("position_gain", ascending=False).iloc[0]
        stats.append(("Biggest gain", f"{top['driver']} {signed(top['position_gain'], 0)}"))
    out = '<div class="stats">'
    for label, value in stats:
        out += f'<div><span class="l">{label}</span><span class="v">{value}</span></div>'
    out += "</div>"
    html(out)

    if len(ok) == 0:
        html('<div class="note">racing did not restart after this safety car, so there is nothing to compare</div>')
    else:
        ok["result"] = "no change"
        ok.loc[ok["position_gain"] > 0, "result"] = "gained"
        ok.loc[ok["position_gain"] < 0, "result"] = "lost"
        ok["pit"] = ok["pitted_during_sc"].map({1: "new tyres", 0: ""})
        ok["right_end"] = ok[["position_before", "position_after"]].max(axis=1)
        order = list(ok.sort_values("position_before")["driver"])
        colors = alt.Scale(domain=["gained", "no change", "lost"], range=[INK, "#a8a398", RED])
        xs = alt.Scale(domain=[0.5, max(20, ok["right_end"].max()) + 1.5])

        base = alt.Chart(ok).encode(y=alt.Y("driver:N", sort=order, title=None))
        move = base.mark_rule(strokeWidth=3).encode(
            x=alt.X("position_before:Q", scale=xs, title="position (1 = leading)",
                    axis=alt.Axis(values=list(range(1, 23)))),
            x2="position_after:Q",
            color=alt.Color("result:N", scale=colors, legend=alt.Legend(title=None, orient="top")))
        start = base.mark_point(size=110, filled=True, color=PAPER, stroke=INK, strokeWidth=2).encode(x="position_before:Q")
        end = base.mark_point(size=140, filled=True, opacity=1).encode(
            x="position_after:Q",
            color=alt.Color("result:N", scale=colors, legend=None),
            tooltip=["driver", "team", alt.Tooltip("position_before:Q", title="when safety car came out"),
                     alt.Tooltip("position_after:Q", title="after racing restarted"),
                     alt.Tooltip("finish_position:Q", title="finished")])
        pit = base.mark_text(align="left", dx=12, fontSize=12, fontWeight=700, color=RED).encode(x="right_end:Q", text="pit:N")

        chart = (move + start + end + pit).properties(height=max(280, 26 * len(ok)), background="transparent")
        chart = (chart.configure_view(strokeWidth=0)
                 .configure_axis(labelColor=GREY, gridColor="#e4e0d6", domainColor=INK, tickColor=INK,
                                 labelFont="Barlow Semi Condensed, Arial Narrow, Arial, sans-serif", labelFontSize=14, labelFontWeight=600,
                                 titleColor=GREY, titleFont="Barlow Semi Condensed, Arial Narrow, Arial, sans-serif", titleFontSize=14)
                 .configure_legend(labelColor=INK, labelFont="Barlow Semi Condensed, Arial Narrow, Arial, sans-serif", labelFontSize=14))
        st.altair_chart(chart, use_container_width=True, theme=None)

        out_list = rows[rows["position_gain"].isna()]["driver"].tolist()
        if len(out_list) > 0:
            html(f'<div class="note">not included (retired or missing data): {", ".join(out_list)}</div>')

html('<div class="foot"><span>Data: OpenF1 API</span><span>Rohan Das, St. Norbert College</span></div>')
