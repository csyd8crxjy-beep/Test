from homeassistant.helpers.entity import Entity

async def async_setup_entry(hass, entry, async_add_entities):
    data = entry.data
    name = data["name"]
    entities = []

    if "temperature_entity" in data:
        entities.append(VirtualSensor(hass, name, "temperature", data["temperature_entity"]))
    if "humidity_entity" in data:
        entities.append(VirtualSensor(hass, name, "humidity", data["humidity_entity"]))
    if "brightness_entity" in data:
        entities.append(VirtualSensor(hass, name, "brightness", data["brightness_entity"]))

    async_add_entities(entities)

class VirtualSensor(Entity):
    def __init__(self, hass, device_name, sensor_type, source_entity_id):
        self.hass = hass
        self._device_name = device_name
        self._sensor_type = sensor_type
        self._source_entity_id = source_entity_id
        self._state = None

    @property
    def name(self):
        return f"{self._device_name} {self._sensor_type.capitalize()}"

    @property
    def unique_id(self):
        return f"{self._device_name.lower()}_{self._sensor_type}"

    @property
    def state(self):
        return self._state

    @property
    def unit_of_measurement(self):
        return {
            "temperature": "°C",
            "humidity": "%",
            "brightness": "lx"
        }.get(self._sensor_type, "")

    async def async_update(self):
        source = self.hass.states.get(self._source_entity_id)
        if source:
            self._state = source.state
