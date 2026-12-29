"""Order entry for TeamLunch: turn item ids and quantities into a Lesson 9 Order.

SPEC: build_order(order_id, person, requests, menu=None) -> Order
  requests is a list of (item_id, quantity) pairs, kept in the given order
  each OrderLine copies item_id, quantity and the menu price as unit_price_cents (integer cents)
  the result is a teamlunch.contracts.Order built from OrderLine values
  menu None means use SAMPLE_MENU
  raise ValueError for an unknown item id, a sold-out item, an empty requests list,
  a quantity that is not an integer >= 1 (reject bool, float and str), or a blank order_id or person
"""
