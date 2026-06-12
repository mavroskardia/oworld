from oworld.items import Material, NewInventory as Inventory, NewItem as Item


class Test_Inventory:

    @classmethod
    def setup_class(cls):
        cls.inv = Inventory()

    def test_construction(self):
        assert self.inv is not None

    def test_properties(self):
        assert type(self.inv.items) is tuple
        assert len(self.inv.items) == 0

    def test_inventory_add_items(self):
        item = Item()
        item.add_material(Material())

        self.inv.add_item(item)
