DOMAIN = "homematic_virtual_device"

async def async_setup_entry(hass, entry):
    hass.data.setdefault(DOMAIN, {})
    hass.data[DOMAIN][entry.entry_id] = entry.data
    await hass.config_entries.async_forward_entry_setup(entry, "sensor")
    return True

async def async_unload_entry(hass, entry):
    unloaded = await hass.config_entries.async_forward_entry_unload(entry, "sensor")
    if unloaded:
        hass.data[DOMAIN].pop(entry.entry_id, None)
    return unloaded
