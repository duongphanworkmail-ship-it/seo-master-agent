"""SEO Master Agent -- CLI entry point.

Usage:
  python main.py full      --niche "phong hop truc tuyen" --keywords "phong hop,video conference" --domain example.com
  python main.py research  --niche "phong hop truc tuyen" --keywords "phong hop truc tuyen"
  python main.py architect --topic "phong hop truc tuyen"
  python main.py write     --brief output/briefs/ten-bai.md
  python main.py write     --all
  python main.py write     --improve output/articles/ten-bai.md
  python main.py optimize  --domain example.com
  python main.py monitor   --domain example.com --keywords "kw1,kw2"
"""
import argparse
import sys
from pathlib import Path

# Fix Unicode output on Windows console
if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except AttributeError:
        pass

sys.path.insert(0, str(Path(__file__).parent))

from config import validate_env


def _parse_keywords(raw: str) -> list[str]:
    return [kw.strip() for kw in raw.split(",") if kw.strip()]


def cmd_full(args: argparse.Namespace) -> None:
    from agents.master_agent import MasterAgent

    keywords = _parse_keywords(args.keywords)
    competitors = _parse_keywords(args.competitors) if args.competitors else None
    agent = MasterAgent()
    agent.run_full_pipeline(
        niche=args.niche,
        seed_keywords=keywords,
        domain=args.domain,
        competitor_urls=competitors,
        market=args.market,
        write_articles=not args.no_write,
    )


def cmd_research(args: argparse.Namespace) -> None:
    from agents.researcher_agent import ResearcherAgent

    keywords = _parse_keywords(args.keywords)
    competitors = _parse_keywords(args.competitors) if getattr(args, "competitors", None) else None
    agent = ResearcherAgent()
    agent.run(seed_keywords=keywords, niche=args.niche, competitor_urls=competitors, market=args.market)


def cmd_architect(args: argparse.Namespace) -> None:
    from agents.architect_agent import ArchitectAgent

    agent = ArchitectAgent()
    agent.run(seed_topic=args.topic)


def cmd_write(args: argparse.Namespace) -> None:
    from agents.writer_agent import WriterAgent

    agent = WriterAgent()
    if args.improve:
        feedback = args.feedback or ""
        agent.run_improve(args.improve, feedback=feedback)
    elif args.all:
        agent.run_all()
    elif args.brief:
        agent.run_single(args.brief)
    else:
        print("[ERROR] Cần chỉ định --brief <path>, --all, hoặc --improve <path>")
        sys.exit(1)


def cmd_optimize(args: argparse.Namespace) -> None:
    from agents.optimizer_agent import OptimizerAgent

    agent = OptimizerAgent()
    agent.run(domain=args.domain)


def cmd_monitor(args: argparse.Namespace) -> None:
    from agents.monitor_agent import MonitorAgent

    keywords = _parse_keywords(args.keywords)
    agent = MonitorAgent()
    agent.run(
        domain=args.domain,
        keywords=keywords,
        market=args.market,
        report_type=args.report_type,
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="SEO Master Agent — Tự động hóa toàn bộ quy trình SEO",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    sub = parser.add_subparsers(dest="command", metavar="COMMAND")

    # ── full ──────────────────────────────────────────────────────────────────
    p_full = sub.add_parser("full", help="Chạy full pipeline (tất cả 5 sub-agents)")
    p_full.add_argument("--niche", required=True, help="Tên niche/lĩnh vực")
    p_full.add_argument("--keywords", required=True, help="Seed keywords, cách nhau bằng dấu phẩy")
    p_full.add_argument("--domain", required=True, help="Domain website (vd: example.com)")
    p_full.add_argument("--competitors", default="", help="Competitor URLs, cách nhau bằng dấu phẩy")
    p_full.add_argument("--market", default="vn", help="Mã thị trường (mặc định: vn)")
    p_full.add_argument("--no-write", action="store_true", help="Bỏ qua bước viết bài")

    # ── research ──────────────────────────────────────────────────────────────
    p_res = sub.add_parser("research", help="Sub-Agent 1: Keyword & Market Research")
    p_res.add_argument("--niche", required=True, help="Tên niche")
    p_res.add_argument("--keywords", required=True, help="Seed keywords")
    p_res.add_argument("--competitors", default="", help="Competitor URLs")
    p_res.add_argument("--market", default="vn", help="Thị trường")

    # ── architect ─────────────────────────────────────────────────────────────
    p_arch = sub.add_parser("architect", help="Sub-Agent 2: Content Architecture")
    p_arch.add_argument("--topic", required=True, help="Seed topic")

    # ── write ─────────────────────────────────────────────────────────────────
    p_write = sub.add_parser("write", help="Sub-Agent 5: SEO Content Writer")
    write_group = p_write.add_mutually_exclusive_group(required=True)
    write_group.add_argument("--brief", help="Path tới 1 brief file")
    write_group.add_argument("--all", action="store_true", help="Viết tất cả briefs")
    write_group.add_argument("--improve", help="Path tới bài viết cần cải thiện")
    p_write.add_argument("--feedback", default="", help="Feedback cụ thể cho --improve")

    # ── optimize ──────────────────────────────────────────────────────────────
    p_opt = sub.add_parser("optimize", help="Sub-Agent 3: On-Page & Technical Optimizer")
    p_opt.add_argument("--domain", required=True, help="Domain cần audit")

    # ── monitor ───────────────────────────────────────────────────────────────
    p_mon = sub.add_parser("monitor", help="Sub-Agent 4: Performance Monitor")
    p_mon.add_argument("--domain", required=True, help="Domain cần monitor")
    p_mon.add_argument("--keywords", required=True, help="Keywords cần track")
    p_mon.add_argument("--market", default="vn", help="Thị trường")
    p_mon.add_argument("--report-type", default="weekly", choices=["weekly", "monthly"],
                       dest="report_type", help="Loại báo cáo")

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(0)

    print("SEO Master Agent — Khởi động...")
    validate_env()

    dispatch = {
        "full": cmd_full,
        "research": cmd_research,
        "architect": cmd_architect,
        "write": cmd_write,
        "optimize": cmd_optimize,
        "monitor": cmd_monitor,
    }
    dispatch[args.command](args)


if __name__ == "__main__":
    main()
