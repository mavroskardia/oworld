import pytest

from oworld.items import Material, NewItem as Item


class Test_Item:

    @classmethod
    def setup_class(cls):
        cls.item = Item()

    def test_constructor(self):
        assert self.item is not None

    def test_properties(self):
        assert self.item.name == 'Unknown Item'
        assert type(self.item.materials) is tuple
        assert len(self.item.materials) == 0
        assert self.item.value == 0

        name = 'Grass Dagger'
        self.item.name = name
        assert self.item.name == name

        material = Material(name='Grass')
        with pytest.raises(AttributeError):
            self.item.materials.append(material)

    def test_add_material(self):
        material = Material()
        self.item.add_material(material)

        assert self.item.materials[0] == material
        assert len(self.item.materials) == 1
