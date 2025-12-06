import voluptuous as vol
from homeassistant import config_entries
import homeassistant.helpers.config_validation as cv

DOMAIN = "homematic_virtual_device"

class ConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    async def async_step_user(self, user_input=None):
        if user_input is not None:
            return self.async_create_entry(title=user_input["name"], data=user_input)

        schema = vol.Schema({
            vol.Required("name"): str,
            vol.Required("temperature_entity"): cv.entity_id,
            vol.Optional("humidity_entity"): cv.entity_id,
            vol.Optional("brightness_entity"): cv.entity_id,
        })

        return self.async_show_form(step_id="user", data_schema=schema)
