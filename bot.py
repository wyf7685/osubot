import nonebot
from bot7685_ext.nonebot import mount_plugin_loader_hook, register_htmlrender_patch
from nonebot.adapters.milky import Adapter as MilkyAdapter

from src.bootstrap import load_config, setup_logger

setup_logger()
mount_plugin_loader_hook()
register_htmlrender_patch()
nonebot.init(_env_file=None, **load_config())
nonebot.get_driver().register_adapter(MilkyAdapter)
nonebot.load_all_plugins(
    module_path=["nonebot_plugin_osubot"],
    plugin_dir=["src/plugins"],
)


if __name__ == "__main__":
    import sys

    if len(sys.argv) == 1:
        import nonebot

        sys.exit(nonebot.run())
    elif sys.argv[1] == "orm":
        from nonebot_plugin_orm.__main__ import main

        sys.argv.pop(1)  # "orm"
        main(prog_name="bot.py orm")
