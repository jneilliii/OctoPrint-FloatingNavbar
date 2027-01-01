# coding=utf-8

import octoprint.plugin

class floatingnavbar(octoprint.plugin.AssetPlugin,octoprint.plugin.SettingsPlugin,octoprint.plugin.TemplatePlugin):

	##~~ AssetPlugin mixin
	
	def get_assets(self):
		return dict(js=["js/floatingnavbar.js"],css=["css/floatingnavbar.css"])
		
	##~~ SettingsPlugin mixin

	def get_settings_defaults(self):
		return dict(buffer_size=20,scroll_distance=100)

	def get_version(self):
		return self._plugin_version

	##~~ TemplatePlugin mixin
	def is_template_autoescaped(self):
		return True
		
	##~~ Softwareupdate hook
	def get_update_information(self):
		return dict(
			floatingnavbar=dict(
				displayName="Floating Navbar",
				displayVersion=self._plugin_version,

				# version check: github repository
				type="github_release",
				user="jneilliii",
				repo="OctoPrint-FloatingNavbar",
				current=self._plugin_version,
				stable_branch=dict(
					name="Stable", branch="master", commitish=["master"]
				),
				prerelease_branches=[
					dict(
						name="Release Candidate",
						branch="rc",
						commitish=["rc", "master"],
					)
				],

				# update method: pip
				pip="https://github.com/jneilliii/OctoPrint-FloatingNavbar/archive/{target_version}.zip"
			)
		)

__plugin_name__ = "Floating Navbar"
__plugin_pythoncompat__ = ">=2.7,<4"

def __plugin_load__():
	global __plugin_implementation__
	__plugin_implementation__ = floatingnavbar()

	global __plugin_hooks__
	__plugin_hooks__ = {
		"octoprint.plugin.softwareupdate.check_config": __plugin_implementation__.get_update_information
	}