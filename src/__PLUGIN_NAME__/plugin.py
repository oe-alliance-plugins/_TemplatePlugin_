from enigma import eTimer, eConsoleAppContainer

from Components.config import config, ConfigNumber, ConfigSelection, ConfigSubsection, ConfigYesNo
from Plugins.Plugin import PluginDescriptor
from Screens.MessageBox import MessageBox
from Screens.Setup import Setup
from Tools.Directories import resolveFilename, SCOPE_CURRENT_PLUGIN

from . import _

PLUGIN_NAME = "__PLUGIN_NAME__"

config.plugins.__PLUGIN_NAME__ = ConfigSubsection()
config.plugins.__PLUGIN_NAME__.enabled = ConfigYesNo(default=True)
config.plugins.__PLUGIN_NAME__.mode = ConfigSelection(default="auto", choices=[
	("auto", _("Automatic")),
	("manual", _("Manual")),
])
config.plugins.__PLUGIN_NAME__.timeout = ConfigNumber(default=30)


class __PLUGIN_NAME__Setup(Setup):
	def __init__(self, session):
		Setup.__init__(self, session, "__PLUGIN_NAME__", plugin="__PLUGIN_TYPE__/__PLUGIN_NAME__")

	def keySave(self):
		config.plugins.__PLUGIN_NAME__.save()
		Setup.keySave(self)


class __PLUGIN_NAME__:
	instance = None

	def __init__(self, session):
		__PLUGIN_NAME__.instance = self
		self.session = session
		self.container = eConsoleAppContainer()
		self.container.appClosed.append(self._commandDone)
		self.container.dataAvail.append(self._dataAvail)
		self.timer = eTimer()
		self.timer.callback.append(self._onTimer)

	def start(self):
		if not config.plugins.__PLUGIN_NAME__.enabled.value:
			return
		timeout = config.plugins.__PLUGIN_NAME__.timeout.value * 1000
		self.timer.start(timeout, True)

	def stop(self):
		self.timer.stop()
		if self.container.running():
			self.container.kill()

	def _onTimer(self):
		self.container.execute("echo '__PLUGIN_NAME__ running'")

	def _dataAvail(self, data):
		print(f"[{PLUGIN_NAME}]", data.decode("utf-8", errors="ignore").strip())

	def _commandDone(self, retval):
		if retval != 0:
			print(f"[{PLUGIN_NAME}] command failed with exit code {retval}")

	def showMessage(self, text, msgtype=MessageBox.TYPE_INFO, timeout=5):
		self.session.open(MessageBox, text, msgtype, timeout)

	def openSetup(self):
		self.session.openWithCallback(self._setupClosed, __PLUGIN_NAME__Setup)

	def _setupClosed(self):
		self.stop()
		self.start()

	def shutdown(self):
		self.stop()
		__PLUGIN_NAME__.instance = None


def autostart(reason, session=None, **kwargs):
	if reason == 0 and session is not None:
		plugin = __PLUGIN_NAME__(session)
		plugin.start()
	elif reason == 1:
		if __PLUGIN_NAME__.instance:
			__PLUGIN_NAME__.instance.shutdown()


def main(session, **kwargs):
	if __PLUGIN_NAME__.instance:
		__PLUGIN_NAME__.instance.openSetup()
	else:
		session.open(__PLUGIN_NAME__Setup)


def Plugins(**kwargs):
	return [
		PluginDescriptor(
			name=PLUGIN_NAME,
			description=_("__PLUGIN_NAME__ description"),
			icon=resolveFilename(SCOPE_CURRENT_PLUGIN, "__PLUGIN_TYPE__/__PLUGIN_NAME__/plugin.png"),
			where=PluginDescriptor.WHERE_PLUGINMENU,
			fnc=main,
		),
		PluginDescriptor(
			where=PluginDescriptor.WHERE_SESSIONSTART,
			fnc=autostart,
		),
	]
