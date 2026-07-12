#-----------------------------------------------------------------------pydantic models------------------------------------------------------------------------
import json
from typing import Annotated, Literal
from uuid import UUID

from pydantic import (
    BaseModel,
    Field,
    SecretStr,
    ValidationError,
    ConfigDict,
)

# --- Pydantic Validator Comparison Table ---
#
            # | Feature                | @model_validator                                 | @field_validator                                 |
            # |-----------------------|--------------------------------------------------|--------------------------------------------------|
            # | Scope                 | Validates the entire model (all fields together)  | Validates a single field (or a set of fields)    |
            # | Use-case              | Cross-field validation, dependent logic           | Per-field validation, type/format checks         |
            # | Decorator location    | On a method of the Pydantic model                | On a method of the Pydantic model                |
            # | Method signature      | Receives the model instance or values dict       | Receives the value of the field (and sometimes cls/info) |
            # | When called           | Before/after standard validation (mode param)    | Before/after standard validation (mode param)    |
            # | Can access other fields? | Yes (all fields at once)                      | No (only the field being validated)              |
            # | Example use           | Check password == confirmed_password             | Check email format, value range, etc.            |
            # | Return value          | The (possibly modified) model or values dict     | The (possibly modified) field value              |
            # | Raises                | ValidationError or ValueError for whole model    | ValidationError or ValueError for the field      |
            # | Typical error message | Refers to the model as a whole                   | Refers to the specific field                     |
            # | Pydantic version      | v2+                                             | v2+                                             |
#
# Summary:
# - Use @model_validator for logic that depends on multiple fields or the whole model.
# - Use @field_validator for logic that only cares about a single field's value.


class user(BaseModel):

# Why should we use ConfigDict ??? Because ConfigDict helps to configure the behavior of the Pydantic model and also it allows us to specify how the model should
# handle certain situations such as extra fields, missing fields, default values, alias names, computed fields, validators, and other aspects of the model and also
# it allows us to customize the behavior of the model according to our requirements and also it allows us to enforce certain rules and constraints on the model
# and also it allows us to ensure that the model behaves in a consistent and predictable manner and also it allows us to avoid unexpected errors and
# issues when working with the model.

#each attribute in ConfigDict means the following:
# populate_by_name=True means that we can use the field names instead of the alias names when creating an instance of the user class and also when accessing the fields of the user class and also when converting the user object to a dictionary or json string and also when validating the input data for creating an instance of the user class and also when validating the input data for updating an instance of the user class and also when validating the input data for any other operation that involves the fields of the user class.
# strict=True means that the input data for creating an instance of the user class should be of the correct type and also it should not contain any extra fields that are not defined in the user class and also it should not contain any missing fields that are defined in the user class and also it should not contain any fields with invalid values that are defined in the user class and also it should not contain any fields with default values that are defined in the user class and also it should not contain any fields with default_factory that are defined in the user class and also it should not contain any fields with alias names that are defined in the user class and also it should not contain any fields with computed_field that are defined in the user class and also it should not contain any fields with model_validator that are defined in the user class and also it should not contain any fields with field_validator that are defined in the user class and also it should not contain any fields with ConfigDict that are defined in the user class.
# extra="allow" means that the input data for creating an instance of the user class can contain extra fields that are not defined in the user class and also it will ignore those extra fields and also it will not raise any error for those extra fields and also it will not include those extra fields in the output of the user object when we convert it to a dictionary or json string and also it will not include those extra fields in the validation process for creating an instance of the user class and also it will not include those extra fields in the validation process for updating an instance of the user class and also it will not include those extra fields in the validation process for any other operation that involves the fields of the user class.
# frozen=True means that the fields of the user class are immutable which means that once we create an instance of the user class with certain values for the fields then we cannot change those values for the fields of that instance and also it will raise an error if we try to change the values for the fields of that instance and also it will not allow us to assign new values to the fields of that instance and also it will not allow us to modify the values for the fields of that instance and also it will not allow us to update the values for the fields of that instance and also it will not allow us to delete the values for the fields of that instance and also it will not allow us to add new fields to that instance and also it will not allow us to remove existing fields from that instance and also it will not allow us to change the type of the fields of that instance and also it will not allow us to change the default values for the fields of that instance and also it will not allow us to change the default_factory for the fields of that instance and  also it will not allow us to change the alias names for the fields of that instance and also it will not allow us to change the computed_field for the fields of that instance and also it will not allow us to change the model_validator for the fields of that instance and also it will not allow us to change the field_validator for the fields of that instance and also it will not allow us to change the ConfigDict for that instance and also it will not allow us to change any other aspect of that instance that is defined in the user class.
# from_attribute means that the fields of the user class can be populated from the attributes of an object that is passed to the constructor of the user class and also it will use the attribute names of that object to populate the fields of the user class and also it will ignore any extra attributes of that object that are not defined in the user class and also it will not raise any error for those extra attributes and also it will not include those extra attributes in the output of the user object when we convert it to a dictionary or json string and also it will not include those extra attributes in the validation process for creating an instance of the user class and also it will not include those extra attributes in the validation process for updating an instance of the user class and also it will not include those extra attributes in the validation process for any other operation that involves the fields of the user class.

    model_config = ConfigDict(populate_by_name=True,strict=True,extra="allow",frozen=True,validate_assignment=True)

#default_factory in a general way means that if we do not provide a value for the id field when creating an instance of the user class then it will automatically generate a unique UUID
# value for the id field using the uuid4 function and assign it to the id field and also it ensures that each user object will have a unique id value which can be used to identify the user object uniquely in the system.

    id: Annotated[int, Field(gt=0, lt=10000,alias="uid")]

# here we are using the Annotated type to specify that the id field is of type int and also to specify the validation rules for the id field using the Field function which says
# that the value of id should be greater than 0 and less than 10000
# id: Annotated[int, Field(gt=0, lt=10000)]

    username:Annotated[str, Field(min_length=3, max_length=20, pattern=r'^[a-zA-Z0-9_]+$')]  #username should be alphanumeric and can contain underscores and should be between 3 and 20 characters long
    firstname:str
    lastname:str
    password: SecretStr
    confirmed_password: SecretStr

    #so in below bio and isadmin are not mandatory but it will be displayed in the result.

    bio:str | None =""
    isadmin:bool | None=False


    # @model_validator(mode="before")
    # def password_confirmpassword_check(cls, values):
    #     if values.get("password") != values.get("confirmed_password"):
    #         raise ValueError("password and confirmed_password do not match")
    #     return values

    # @model_validator(mode="after")
    # def check_user_fields(self):
    #     if self.password != self.confirmed_password:
    #         raise ValueError("Passwords do not match")
    #     # Username and firstname must not be the same
    #     if self.username == self.firstname:
    #         raise ValueError("Username and firstname cannot be the same")
    #     # If isadmin is True, bio must not be empty
    #     if self.isadmin and not self.bio:
    #         raise ValueError("Bio cannot be empty if user is admin")
    #     return self
    #
    # @computed_field
    # @property
    # def display_name(self) -> str:
    #     if self.firstname and self.lastname:
    #         return f"{self.firstname} {self.lastname}"
    #     return self.username

# try:
#     username=input("enter username: ")
#     firstname=input("enter first name: ")
#     lastname=input("enter last name: ")
#     password=input("enter password: ")
#     confirmed_password=input("enter confirmed_password: ")
#     user=user(username=username,firstname=firstname,lastname=lastname,password=password,confirmed_password=confirmed_password)
#     print(user,type(user)) #normal print statement will call the __str__ method of the user class which is provided by the BaseModel class and it will return the string representation of the user object in a readable format
#     print(user.model_dump(),type(user.model_dump())) #this is used to convert the pydantic model to a dictionary
#     print(user.model_dump_json(indent=3),type(user.model_dump_json())) #this is used to convert the pydantic model to a json string
# except ValidationError as ve:
#     print(ve)

class wishlist(BaseModel):
    # name is NOT a field here — it becomes the dictionary KEY in wish_list
    # e.g. wish_list: { "personal": { "item1": "...", ... }, "official": { ... } }
    item1:str
    item2:str
    item3:str


class wish(BaseModel):
# here this is called nested pydantic model because we are using the user model as a field in the wish model and this is also called composition in object oriented programming because
# we are composing the wish model with the user model and also it is a way to reuse the user model in the wish model without having to redefine the fields of the user model in the wish
# model and also it allows us to create a relationship between the wish model and the user model which means that each wish object will have a user object associated with it and also
# it allows us to access the fields of the user model using the name field of the wish model (i.e. wish.name.username will give us the username of the user associated with that wish)

    id: Annotated[int,Field(gt=0)] = Field(alias="id")

    userinfo: user

    # astrology_message and status belong to the Wish, not the User
    # a user can have multiple wishes with different messages and statuses
    astrology_message: str
    status: Literal["pending", "completed", "cancelled"] = "pending"

    # wish_list is now a dict where:
    #   KEY   = wish list name  (e.g. "personal", "official", "Birthday Gifts")
    #   VALUE = wishlist object with item1, item2, item3
    # Example input:
    #   "wish_list": {
    #       "personal":  { "item1": "Book",    "item2": "Pen",    "item3": "Laptop" },
    #       "official":  { "item1": "Bicycle", "item2": "Helmet", "item3": "Gloves" }
    #   }


    wish_list: dict[str, wishlist] = Field(default_factory=dict)

#the below code is for custom validation of the inputs and here we are using the field_validator decorator to specify that the validation function is for the username field and
# also we are using the classmethod decorator to specify that the validation function is a class method which means that it can be called on the class itself rather than on an instance
# of the class and also we are using the value of the username field as an argument to the validation function and also we are checking if the value of the username field is equal to
# 'admin' then we are raising a ValueError with a custom error message and if the value of the username field is not equal to 'admin' then we are returning the value of the username
# field which means that it is valid.

#the 2 arguments cls,v are the class itself and the value of the field that we want to validate respectively and the return value of the validation function should be the validated
# value of the field which means that if the value is valid then we should return the value and if the value is not valid then we should raise a ValueError with a custom error message.

#the below is after validation.

    # Removed invalid username validator: wish model does not have a username field
    # @field_validator('username')
    # @classmethod
    # def username_cannot_be_admin(cls, v:str) ->str:
    #     if v.lower() == 'admin':
    #         raise ValueError("username cannot be 'admin'")
    #     return v.lower()
    #
    # #the below is before validation.This triggers before the standard validation process and it allows us to modify the input value before it is validated by the standard validation process and here we are using the field_validator decorator with mode='before' to specify that this validation function should be called before the standard validation process and also we are using the classmethod decorator to specify that this validation function is a class method and also we are using the value of the name field as an argument to the validation function and also we are checking if the value of the name field does not start with 'Mr', 'Ms', or 'Mrs' then we are adding 'Mr. ' as a prefix to the value of the name field and then we are returning the modified value of the name field which means that it is valid.
    # @field_validator('name',mode='before')
    # @classmethod
    # def add_lastname(cls, v):
    #     if v and not v.startswith(('Mr', 'Ms', 'Mrs')):
    #         return "Mr. " + v
    #     return v
# try:
#     astrology_message = input("enter astrology_message: ")
#     wish_list_str = input("enter list of values (e.g. [{'item': 'a'}, {'item': 'b'}]) [optional]: ")
#     if wish_list_str.strip():
#         # this below line is to convert the string representation of the list of dictionaries to an actual list of dictionaries using the ast.literal_eval() function which safely evaluates
#         # a string containing a Python literal or container display and returns the corresponding Python object and also it is safer than using the eval function because it only evaluates
#         # literals and does not execute arbitrary code.
#         wish_list = ast.literal_eval(wish_list_str)
#         wish_obj = wish(astrology_message=astrology_message,wish_list=wish_list)
#     else:
#         wish_obj = wish(astrology_message=astrology_message)
#     print(wish_obj, type(wish_obj))
#     print(wish_obj.model_dump(), type(wish_obj.model_dump()))
#     print(wish_obj.model_dump_json(indent=4), type(wish_obj.model_dump_json()))
# except ValueError as ve:
#     print(ve)
# except Exception as e:
#     print("Error:", e)
#here below the input_data is of dictionary type and it contains the data for creating an instance of the wish class and also it will be validated according to the fields and validation rules defined in the wish class and if the input data is valid then it will return an instance of the wish class with the validated data and if the input data is not valid then it will raise a ValidationError with a custom error message.
# input_data = [
#     {
#         "id": 1,
#         "astrology_message": "You will have a great day!",
#         "status": "pending",
#         "userinfo": {
#             "id": 1,
#             "username": "testuser1",
#             "firstname": "John",
#             "lastname": "Doe",
#             "password": "securepass123",
#             "confirmed_password": "securepass123",
#             "bio": "A test user for the wish system.",
#             "isadmin": False
#         },
#         "wish_list": {
#             "Birthday Gifts": {"item1": "Book",    "item2": "Pen",    "item3": "Laptop"},
#             "Sports Equipment": {"item1": "Bicycle", "item2": "Helmet", "item3": "Gloves"}
#         }
#     },
#     {
#         "id": 2,
#         "astrology_message": "Great things are coming your way!",
#         "status": "pending",
#         "userinfo": {
#             "id": 2,
#             "username": "testuser2",
#             "firstname": "Jane",
#             "lastname": "Doe",
#             "password": "securepass123",
#             "confirmed_password": "securepass123",
#             "bio": "A test user for the wish system.",
#             "isadmin": False
#         },
#         "wish_list": {
#             "Personal":  {"item1": "Notebook", "item2": "Watch",  "item3": "Shoes"},
#             "Official":  {"item1": "Laptop",   "item2": "Mouse",  "item3": "Keyboard"}
#         }
#     }
# ]

# try:
#wishes is a pydantic model object which is created by passing the input_data to the wish class and it will validate the input_data according to the fields and validation rules defined
# in the wish class and if the input_data is valid then it will return a list of wish objects with the validated data and if the input_data is not valid then it will raise a ValidationError
# with a custom error message.

#**item means that we are unpacking the dictionary item and passing the key-value pairs of the dictionary as keyword arguments to the wish class constructor
# and also it allows us to create an instance of the wish class with the data from the input_data dictionary without having to specify each field of the wish class explicitly
# and also it allows us to create multiple instances of the wish class in a loop by iterating over the list of dictionaries in the input_data and unpacking each dictionary as
# keyword arguments to the wish class constructor

    # wishes = [wish(**item) for item in input_data]

# Exclude password fields from nested userinfo dict for JSON serialization
#model_dump() function is used for converting the pydantic model to a dictionary and here we are using the exclude parameter of the model_dump() function to specify that we want to exclude
# the password and confirmed_password fields from the userinfo dictionary when we convert the wish object to a dictionary and also we are using a list comprehension to iterate over the list
# of wish objects and convert each wish object to a dictionary with the specified fields excluded and then we are storing the resulting list of dictionaries in the api_response variable and
# then we are printing the api_response variable in a pretty JSON format using the json.dumps() function with indent=4 for better readability.
#
#     api_response = [w.model_dump(exclude={"userinfo": {"password", "confirmed_password"}}) for w in wishes]
#     print(json.dumps(api_response, indent=4))
# except ValidationError as ve:
#     print(ve)
