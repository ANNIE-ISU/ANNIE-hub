"""python -m lappd_clean {learn,correct,check,export} --help"""
import argparse
import numpy as np
from . import readers, corrections, pipeline, check


def main():
    p = argparse.ArgumentParser(prog="python -m lappd_clean")
    sub = p.add_subparsers(dest="cmd", required=True)
    for name, text in (("learn", "measure a run's corrections -> calibration file"),
                       ("correct", "work out every event's corrections -> corrections file"),
                       ("check", "report how well a calibration works on events it was not learned from"),
                       ("export", "write clean waveforms, using a corrections file")):
        s = sub.add_parser(name, help=text)
        s.add_argument("input")
        s.add_argument("--format", default="annietree", choices=readers.READERS)
        s.add_argument("--max-events", type=int)
        if name == "learn":
            s.add_argument("--lappd", type=int, required=True)
        else:
            s.add_argument("--corrections" if name == "export" else "--calibration", dest="cal", required=True)
        if name != "check":
            s.add_argument("-o", "--output", required=True)
    a = p.parse_args()
    cal = cor = None
    if a.cmd != "learn":
        cal, cor = corrections.load(a.cal)
    wf = readers.READERS[a.format](a.input, a.lappd if a.cmd == "learn" else cal.lappd_id, a.max_events)
    if a.cmd == "learn":
        cal = pipeline.learn(wf)
        corrections.save(a.output, cal)
        print(f"learned from {len(cal.learned_from)} of {len(wf)} events -> {a.output}")
    elif a.cmd == "correct":
        cor = pipeline.correct(wf, cal)
        corrections.save(a.output, cal, cor)
        print(f"{len(cor)} events -> {a.output}")
    elif a.cmd == "check":
        print(check.report(wf, cal))
    else:
        if cor is None:
            raise SystemExit("that file has no per-event corrections; run `correct` first")
        if not np.array_equal(cor.event_id[:len(wf)], wf.event_id):
            raise SystemExit("the corrections file does not match these events")
        import h5py
        with h5py.File(a.output, "w") as f:
            d = f.create_dataset("clean_mv", (len(wf), len(cal.channels.strip), 256), "f4", compression="gzip", compression_opts=1)
            for i in range(0, len(wf), 500):
                d[i:i + 500] = corrections.construct(wf.data[i:i + 500], cal, cor.select(i, min(i + 500, len(wf))))
            f["event_id"], f["flags"], f["trigger_time"] = wf.event_id, cor.flags[:len(wf)], cor.trigger_time[:len(wf)]
        print(f"{len(wf)} events -> {a.output}")


if __name__ == "__main__":
    main()
