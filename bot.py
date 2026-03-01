import nonebot
from nonebot.adapters.milky import Adapter as MilkyAdapter
from nonebot.adapters.onebot.v11 import Adapter as OneBotV11Adapter

from src.bootstrap import load_config, setup_logger
from src.patch_htmlrender import patch_htmlrender

setup_logger()
nonebot.init(_env_file=None, **load_config())
nonebot.get_driver().register_adapter(OneBotV11Adapter)
nonebot.get_driver().register_adapter(MilkyAdapter)
patch_htmlrender()
nonebot.load_all_plugins(
    module_path=["nonebot_plugin_osubot"],
    plugin_dir=["src/plugins"],
)
app = nonebot.get_app()

if __name__ == "__main__":
    nonebot.run()
