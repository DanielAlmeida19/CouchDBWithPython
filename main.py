from model import Person, Contact, Address
from repository import PersonRepository
from datetime import date

person = Person(
    None, None,
    "Daniel",
    date(2003, 5, 19),
    Contact("99797979", "daniel@email.com"),
    [
        Address("Rua 1", "Cidade 1"),
        Address("Rua 2", "Cidade 2")
    ]
)

personRepository = PersonRepository()
# personRepository.save(person)


# person2 = personRepository.find_by_id("1965000564b92c94d93be85c47002496")
# assert person is not None
# print(person.to_dict())

# person._id = "1965000564b92c94d93be85c47002496"
# person._rev = "1-9a6a766a96f85d9a8e7791c37030ab34"
# person._name = "Daniel Almeida"
# personRepository.update(person)

identification = (
    "1965000564b92c94d93be85c47002496",
    "2-7f8f15ceae5c2f82433972cc8e8abe0d"
)

personRepository.delete_by_id(*identification)
