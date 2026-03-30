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


def run_orm_upgrade() -> None:
    import asyncio

    from src.orm_upgrade import orm_upgrade

    asyncio.run(orm_upgrade())


if __name__ == "__main__":
    import sys

    if "orm-upgrade" not in sys.argv:
        nonebot.run()
    else:
        run_orm_upgrade()
