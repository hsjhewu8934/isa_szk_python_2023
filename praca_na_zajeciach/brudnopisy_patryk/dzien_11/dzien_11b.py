from unittest.mock import Mock, MagicMock


mock = Mock()
print(id(mock))
# mock.return_value = 42
print(mock())

mock.atricute = 2
print(mock.attribute.attribute.attribute)
print(mock.atricute)

mock.method.return_value = 42
print(mock.method("asd", 123123, 123123, 123123, 123123, 123123))




