"""
Author: Louis Goodnews
Date: 2025-10-05
"""

import json
import uuid

from pathlib import Path
from typing import Any, Final, Optional, Self

from frogdb.common.constants import CWD

from frogdb.utils.files import FileOpener, FileSaver


class Table:
    """
    A class representing a table in the FrogDB library.
    """

    def __init__(
        self,
        identifier: uuid.UUID,
        name: str,
        path: Path,
        data: Optional[dict[str, Any]] = None,
        definition: Optional[dict[str, Any]] = None,
        metadata: Optional[dict[str, Any]] = None,
    ) -> None:
        """
        Initialize a new table instance.

        Args:
            identifier (uuid.UUID): The UUID identifier of the table.
            name (str): The name of the table.
            path (Path): The path to the table file.
            data (Optional[dict[str, Any]], optional): The data dictionary of the table. Defaults to None.
            definition (Optional[dict[str, Any]], optional): The definition dictionary of the table. Defaults to None.
            metadata (Optional[dict[str, Any]], optional): The metadata dictionary of the table. Defaults to None.

        Returns:
            None
        """

        # Check if any data dictationary is passed
        if data is None:
            # Initialize an empty dictionary to an empty dictionary
            data = {
                "total": 0,
                "values": {},
            }

        # Store the passed data in an instance variable
        self._data: dict[str, Any] = data

        # Check if any definition dictionary is passed
        if definition is None:
            # Initialize an empty dictionary to an empty dictionary
            definition = {}

        # Store the passed definition in an instance variable
        self._definition: dict[str, Any] = definition

        # Initialize the filename and store it in an instance variable
        self._filename: str = f"{name}.json"

        # Initialize the filepath and store it in an instance variable
        self._filepath: Path = path / self._filename

        # Store the passed UUID identifier in an instance variable
        self._identifier: uuid.UUID = identifier

        # Store the passed name in an instance variable
        self._name: str = name

        # Store the passed path in an instance variable
        self._path: Path = path

        # Check if any metadata dictionary is passed
        if metadata is None:
            # Initialize an empty dictionary to an empty dictionary
            metadata = {}

        # Store the passed metadata in an instance variable
        self._metadata: dict[str, Any] = metadata

    @property
    def definition(self) -> dict[str, Any]:
        """
        Return the definition dictionary of the table.

        Returns:
            dict[str, Any]: The definition dictionary of the table.
        """
        return dict(self._definition)

    @property
    def filename(self) -> str:
        """
        Return the filename of the table.

        Returns:
            str: The filename of the table.
        """
        return self._filename

    @property
    def filepath(self) -> Path:
        """
        Return the filepath of the table.

        Returns:
            Path: The filepath of the table.
        """
        return self._filepath

    @property
    def identifier(self) -> uuid.UUID:
        """
        Return the UUID identifier of the table.

        Returns:
            uuid.UUID: The UUID identifier of the table.
        """
        return self._identifier

    @property
    def metadata(self) -> dict[str, Any]:
        """
        Return the metadata dictionary of the table.

        Returns:
            dict[str, Any]: The metadata dictionary of the table.
        """
        return dict(self._metadata)

    @property
    def name(self) -> str:
        """
        Return the name of the table.

        Returns:
            str: The name of the table.
        """
        return self._name

    @property
    def path(self) -> Path:
        """
        Return the path to the table file.

        Returns:
            Path: The path to the table file.
        """
        return self._path

    @property
    def total(self) -> int:
        """
        Return the total number of values in the table.

        Returns:
            int: The total number of values in the table.
        """
        return self._data.get(
            "total",
            0,
        )

    @total.setter
    def total(
        self,
        value: int,
    ) -> None:
        """
        Set the total number of values in the table.

        Args:
            value (int): The total number of values in the table.

        Returns:
            None
        """
        self._data["total"] = value

    @property
    def values(self) -> list[Any]:
        """
        Return the values list of the table.

        Returns:
            list[Any]: The values list of the table.
        """
        return list(
            self._data.get(
                "values",
                {},
            ).keys()
        )

    def __contains__(
        self,
        value: dict[str, Any],
    ) -> bool:
        """
        Check if the table contains a value.

        Args:
            value (dict[str, Any]): The value to check for.

        Returns:
            bool: True if the table contains the value, False otherwise.
        """
        return value in self._data["values"].keys()

    def __delitem__(
        self,
        key: str,
    ) -> None:
        """
        Delete a key from the table.

        Args:
            key (str): The key to delete.

        Returns:
            None
        """

        # Check, if the passed key is not numerical
        if not key.isnumeric():
            # Return None
            return None

        # Delete the passed key
        del self._data["values"][key]

    def __eq__(
        self,
        other: "Table",
    ) -> bool:
        """
        Check if the table is equal to another table.

        Args:
            other (Table): The other table to compare to.

        Returns:
            bool: True if the table is equal to the other table, False otherwise.
        """

        # Check if the passed object is an instance of Table
        if not isinstance(
            other,
            Table,
        ):
            # Return False
            return False

        # Return the comparison result
        return self._data == other._data

    def __getitem__(
        self,
        key: str,
    ) -> Optional[Any]:
        """
        Get the value of a key in the table.

        Args:
            key (str): The key to get the value of.

        Returns:
            Optional[Any]: The value of the key, or None if the key does not exist.
        """

        # Check, if the passed key is not numerical
        if not key.isnumeric():
            # Return None
            return None

        # Return the value of the passed key
        return self._data["values"][key]

    def __ge__(
        self,
        other: "Table",
    ) -> bool:
        """
        Check if the table is greater than or equal to another table.

        Args:
            other (Table): The other table to compare to.

        Returns:
            bool: True if the table is greater than or equal to the other table, False otherwise.
        """

        # Check if the passed object is an instance of Table
        if not isinstance(
            other,
            Table,
        ):
            # Return False
            return False

        # Return the comparison result
        return self.total >= other.total

    def __gt__(
        self,
        other: "Table",
    ) -> bool:
        """
        Check if the table is greater than another table.

        Args:
            other (Table): The other table to compare to.

        Returns:
            bool: True if the table is greater than the other table, False otherwise.
        """

        # Check if the passed object is an instance of Table
        if not isinstance(
            other,
            Table,
        ):
            # Return False
            return False

        # Return the comparison result
        return self.total > other.total

    def __le__(
        self,
        other: "Table",
    ) -> bool:
        """
        Check if the table is less than or equal to another table.

        Args:
            other (Table): The other table to compare to.

        Returns:
            bool: True if the table is less than or equal to the other table, False otherwise.
        """

        # Check if the passed object is an instance of Table
        if not isinstance(
            other,
            Table,
        ):
            # Return False
            return False

        # Return the comparison result
        return self.total <= other.total

    def __len__(self) -> int:
        """
        Return the number of values in the table.

        Returns:
            int: The number of values in the table.
        """
        return self.total

    def __lt__(
        self,
        other: "Table",
    ) -> bool:
        """
        Check if the table is less than another table.

        Args:
            other (Table): The other table to compare to.

        Returns:
            bool: True if the table is less than the other table, False otherwise.
        """

        # Check if the passed object is an instance of Table
        if not isinstance(
            other,
            Table,
        ):
            # Return False
            return False

        # Return the comparison result
        return self.total < other.total

    def __repr__(self) -> str:
        """
        Return a string representation of the table.

        Returns:
            str: A string representation of the table.
        """
        return f"<{self.__class__.__name__}(data=[{self.total} {'entry' if self.total == 1 else 'entries'}], definition={self.definition}, identifier={self.identifier}, name={self.name}, path={self.path})>"

    def __setitem__(
        self,
        key: str,
        value: Any,
    ) -> None:
        """
        Set the value of a key in the table.

        Args:
            key (str): The key to set the value of.
            value (Any): The value to set.

        Returns:
            None
        """

        # Check, if the passed key is not numerical
        if not key.isnumeric():
            # Return None
            return None

        # Set the value of the passed key
        self._data["values"][key] = value

    def __str__(self) -> str:
        """
        Return a string representation of the table.

        Returns:
            str: A string representation of the table.
        """
        return self.__repr__()

    def add_definition(
        self,
        key: str,
        value: Any,
    ) -> None:
        """
        Add a definition to the table.

        Args:
            key (str): The key to add the definition to.
            value (Any): The value to add.

        Returns:
            None
        """
        self._definition[key] = value

    def add_metadata(
        self,
        key: str,
        value: Any,
    ) -> None:
        """
        Add metadata to the table.

        Args:
            key (str): The key to add the metadata to.
            value (Any): The value to add.

        Returns:
            None
        """
        self._metadata[key] = value

    def clear(self) -> None:
        """
        Clear the table.

        Returns:
            None
        """
        self._data["values"] = {}
        self.total = 0

    def empty(self) -> bool:
        """
        Check if the table is empty.

        Returns:
            bool: True if the table is empty, False otherwise.
        """
        return self.total == 0

    def get(
        self,
        index: str,
    ) -> Optional[Any]:
        """
        Get data from the table.

        Args:
            index (str): The index of the data to get.

        Returns:
            Optional[Any]: The data, or None if the index does not exist.
        """
        return self._data["values"].get(
            index,
            None,
        )

    def get_all(self) -> dict[str, Any]:
        """
        Get all data from the table.

        Returns:
            dict[str, Any]: The data.
        """
        return self._data["values"]

    def get_definition(
        self,
        key: str,
    ) -> Optional[Any]:
        """
        Get definition from the table.

        Args:
            key (str): The key to get the definition from.

        Returns:
            Optional[Any]: The definition, or None if the key does not exist.
        """
        return self._definition.get(
            key,
            None,
        )

    def get_metadata(
        self,
        key: str,
    ) -> Optional[Any]:
        """
        Get metadata from the table.

        Args:
            key (str): The key to get the metadata from.

        Returns:
            Optional[Any]: The metadata, or None if the key does not exist.
        """
        return self._metadata.get(
            key,
            None,
        )

    def get_or_default(
        self,
        index: str,
        default: Optional[Any] = None,
    ) -> Optional[Any]:
        """
        Get data from the table, or a default value if the index does not exist.

        Args:
            index (str): The index of the data to get.
            default (Optional[Any], optional): The default value to return if the index does not exist. Defaults to None.

        Returns:
            Optional[Any]: The data, or the default value if the index does not exist.
        """
        return self._data["values"].get(
            index,
            default,
        )

    def insert(
        self,
        data: dict[str, Any],
    ) -> str:
        """
        Insert data into the table.

        Args:
            data (dict[str, Any]): The data to insert.

        Returns:
            str: The identifier of the inserted data.
        """

        # Get the index of the inserted data
        index: str = str(self.total)

        # Insert the data
        self._data["values"][index] = data

        # Increment the total
        self.total += 1

        # Return the identifier of the inserted data
        return index

    def load(self) -> None:
        """
        Load the table from the file.

        Returns:
            None

        Raises:
            Exception: If any error occurs.
        """

        # Check, if the file exists
        if not self.filepath.exists():
            # Return early
            return

        try:
            # Load the table from the file
            data: dict[str, Any] = json.loads(FileOpener.open(path=self.filepath))

            # Set the data of the table
            self._data = data["data"]
        except Exception as e:
            # Re-raise the exception to the caller
            raise e

    def pop(
        self,
        index: str,
    ) -> Optional[Any]:
        """
        Pop data from the table.

        Args:
            index (str): The index of the data to pop.

        Returns:
            Optional[Any]: The data, or None if the index does not exist.
        """

        # Pop the data
        value: Optional[Any] = self._data["values"].pop(
            index,
            None,
        )

        # Check if the value is None
        if value is None:
            # Return None
            return None

        # Decrement the total
        self.total -= 1

        # Return the value
        return value

    def pop_or_default(
        self,
        index: str,
        default: Optional[Any] = None,
    ) -> Optional[Any]:
        """
        Pop data from the table, or a default value if the index does not exist.

        Args:
            index (str): The index of the data to pop.
            default (Optional[Any], optional): The default value to return if the index does not exist. Defaults to None.

        Returns:
            Optional[Any]: The data, or the default value if the index does not exist.
        """

        # Pop the data
        value: Optional[Any] = self._data["values"].pop(
            index,
            None,
        )

        # Check if the value is None
        if value is None:
            # Return the default value
            return default

        # Decrement the total
        self.total -= 1

        # Return the value
        return value

    def remove(
        self,
        index: str,
    ) -> None:
        """
        Remove data from the table.

        Args:
            index (str): The index of the data to remove.

        Returns:
            None
        """

        # Remove the data
        del self._data["values"][index]

        # Decrement the total
        self.total -= 1

    def remove_definition(
        self,
        key: str,
    ) -> None:
        """
        Remove definition from the table.

        Args:
            key (str): The key to remove the definition from.

        Returns:
            None
        """
        del self._metadata[key]

    def remove_metadata(
        self,
        key: str,
    ) -> None:
        """
        Remove metadata from the table.

        Args:
            key (str): The key to remove the metadata from.

        Returns:
            None
        """
        del self._metadata[key]

    def save(self) -> None:
        """
        Save the table to a file.

        Args:
            None

        Returns:
            None

        Raises:
            Exception: If an error occurs.
        """
        try:
            FileSaver.save(
                content=self.to_json(),
                path=self.filepath,
            )
        except Exception as e:
            # Re-raise the exception to the caller
            raise e

    def to_dict(self) -> dict[str, Any]:
        """
        Convert the table to a dictionary.

        Returns:
            dict[str, Any]: The table as a dictionary.
        """

        return {
            "data": self._data,
            "definition": self._definition,
            "identifier": str(self.identifier),
            "metadata": self._metadata,
            "name": self.name,
            "path": str(self.path),
        }

    def to_json(self) -> str:
        """
        Convert the table to a JSON string.

        Returns:
            str: The table as a JSON string.
        """
        return json.dumps(
            obj=self.to_dict(),
            indent=4,
        )

    def update(
        self,
        index: str,
        **kwargs,
    ) -> None:
        """
        Update data in the table.

        Args:
            index (str): The index of the data to update.
            **kwargs: The keyword arguments to update.

        Returns:
            None
        """
        self._data["values"][index].update(**kwargs)


class TableFactory:
    """
    A factory class for creating table instances.
    """

    @classmethod
    def create(
        cls,
        name: str,
        data: Optional[dict[str, Any]] = None,
        definition: Optional[dict[str, Any]] = None,
        metadata: Optional[dict[str, Any]] = None,
        path: Optional[Path] = None,
    ) -> Table:
        """
        Create a new table instance.

        Args:
            data (Optional[dict[str, Any]], optional): The data dictionary of the table. Defaults to None.
            definition (Optional[dict[str, Any]], optional): The definition dictionary of the table. Defaults to None.
            metadata (Optional[dict[str, Any]], optional): The metadata dictionary of the table. Defaults to None.
            name (str): The name of the table.
            path (Optional[Path], optional): The path to the table file. Defaults to None.

        Returns:
            Table: The created table instance.
        """

        # Generate a UUID identifier
        identifier: uuid.UUID = uuid.uuid4()

        # Check if the path is None
        if path is None:
            # Set the path to the current working directory
            path = CWD

        # Return the created table instance
        return Table(
            data=data,
            definition=definition,
            identifier=identifier,
            metadata=metadata,
            name=name,
            path=path,
        )

    @classmethod
    def create_default(
        cls,
        name: str,
    ) -> Table:
        """
        Create a default table instance.

        Args:
            name (str): The name of the table.

        Returns:
            Table: The created table instance.
        """

        # Return the created table instance
        return cls.create(name=name)


class TableBuilder:
    """
    A builder class for creating table instances.
    """

    def __init__(self) -> None:
        """
        Initialize the TableBuilder instance.

        Args:
            None

        Returns:
            None
        """

        # Initialize the configuration dictionary instance variable
        self._configuration: dict[str, Any] = {}

    @property
    def configuration(self) -> dict[str, Any]:
        """
        Return the configuration dictionary.

        Returns:
            dict[str, Any]: The configuration dictionary.
        """
        return self._configuration

    def __contains__(
        self,
        key: str,
    ) -> bool:
        """
        Check if a key is in the configuration dictionary.

        Args:
            key (str): The key to check.

        Returns:
            bool: True if the key is in the configuration dictionary, False otherwise.
        """
        return key in self._configuration

    def __delitem__(
        self,
        key: str,
    ) -> None:
        """
        Delete a key from the configuration dictionary.

        Args:
            key (str): The key to delete.

        Returns:
            None
        """
        del self._configuration[key]

    def __eq__(
        self,
        other: "TableBuilder",
    ) -> bool:
        """
        Check if the table builder is equal to another table builder.

        Args:
            other (TableBuilder): The other table builder to compare to.

        Returns:
            bool: True if the table builder is equal to the other table builder, False otherwise.
        """

        # Check if the passed object is an instance of TableBuilder
        if not isinstance(
            other,
            TableBuilder,
        ):
            # Return False
            return False

        # Return the comparison result
        return self._configuration == other._configuration

    def __ge__(
        self,
        other: "TableBuilder",
    ) -> bool:
        """
        Check if the table builder is greater than or equal to another table builder.

        Args:
            other (TableBuilder): The other table builder to compare to.

        Returns:
            bool: True if the table builder is greater than or equal to the other table builder, False otherwise.
        """

        # Check if the passed object is an instance of TableBuilder
        if not isinstance(
            other,
            TableBuilder,
        ):
            # Return False
            return False

        # Return the comparison result
        return self._configuration >= other._configuration

    def __getitem__(
        self,
        key: str,
    ) -> Any:
        """
        Get the value of a key in the configuration dictionary.

        Args:
            key (str): The key to get the value of.

        Returns:
            Any: The value of the key.
        """
        return self._configuration[key]

    def __gt__(
        self,
        other: "TableBuilder",
    ) -> bool:
        """
        Check if the table builder is greater than another table builder.

        Args:
            other (TableBuilder): The other table builder to compare to.

        Returns:
            bool: True if the table builder is greater than the other table builder, False otherwise.
        """

        # Check if the passed object is an instance of TableBuilder
        if not isinstance(
            other,
            TableBuilder,
        ):
            # Return False
            return False

        # Return the comparison result
        return self._configuration > other._configuration

    def __le__(
        self,
        other: "TableBuilder",
    ) -> bool:
        """
        Check if the table builder is less than or equal to another table builder.

        Args:
            other (TableBuilder): The other table builder to compare to.

        Returns:
            bool: True if the table builder is less than or equal to the other table builder, False otherwise.
        """

        # Check if the passed object is an instance of TableBuilder
        if not isinstance(
            other,
            TableBuilder,
        ):
            # Return False
            return False

        # Return the comparison result
        return self._configuration <= other._configuration

    def __len__(self) -> int:
        """
        Return the number of keys in the configuration dictionary.

        Returns:
            int: The number of keys in the configuration dictionary.
        """
        return len(self._configuration)

    def __lt__(
        self,
        other: "TableBuilder",
    ) -> bool:
        """
        Check if the table builder is less than another table builder.

        Args:
            other (TableBuilder): The other table builder to compare to.

        Returns:
            bool: True if the table builder is less than the other table builder, False otherwise.
        """

        # Check if the passed object is an instance of TableBuilder
        if not isinstance(
            other,
            TableBuilder,
        ):
            # Return False
            return False

        # Return the comparison result
        return self._configuration < other._configuration

    def __repr__(self) -> str:
        """
        Return a string representation of the table builder.

        Returns:
            str: A string representation of the table builder.
        """
        return f"<{self.__class__.__name__}(configuration={self.configuration})>"

    def __setitem__(
        self,
        key: str,
        value: Any,
    ) -> None:
        """
        Set the value of a key in the configuration dictionary.

        Args:
            key (str): The key to set the value of.
            value (Any): The value to set.

        Returns:
            None
        """
        self._configuration[key] = value

    def __str__(self) -> str:
        """
        Return a string representation of the table builder.

        Returns:
            str: A string representation of the table builder.
        """
        return self.__repr__()

    def build(self) -> Table:
        """
        Build the table.

        Returns:
            Table: The built table.
        """

        # Create a new Table object
        table: Table = TableFactory.create(**self._configuration)

        # Clear the configuration dictionary
        self._configuration.clear()

        # Return the Table object to the caller
        return table

    def with_data(
        self,
        value: dict[str, Any],
    ) -> Self:
        """
        Set the data dictionary of the table builder.

        Args:
            value (dict[str, Any]): The data dictionary of the table.

        Returns:
            TableBuilder: The table builder instance.
        """

        # Set the data dictionary of the table builder
        self["data"] = value

        # Return the TableBuilder instance to the caller
        return self

    def with_definition(
        self,
        value: dict[str, Any],
    ) -> Self:
        """
        Set the definition dictionary of the table builder.

        Args:
            value (dict[str, Any]): The definition dictionary of the table.

        Returns:
            TableBuilder: The table builder instance.
        """

        # Set the definition dictionary of the table builder
        self["definition"] = value

        # Return the TableBuilder instance to the caller
        return self

    def with_metadata(
        self,
        value: dict[str, Any],
    ) -> Self:
        """
        Set the metadata dictionary of the table builder.

        Args:
            value (dict[str, Any]): The metadata dictionary of the table.

        Returns:
            TableBuilder: The table builder instance.
        """

        # Set the metadata dictionary of the table builder
        self["metadata"] = value

        # Return the TableBuilder instance to the caller
        return self

    def with_name(
        self,
        value: str,
    ) -> Self:
        """
        Set the name of the table builder.

        Args:
            value (str): The name of the table.

        Returns:
            TableBuilder: The table builder instance.
        """

        # Set the name of the table builder
        self["name"] = value

        # Return the TableBuilder instance to the caller
        return self

    def with_path(
        self,
        value: Path,
    ) -> Self:
        """
        Set the path of the table builder.

        Args:
            value (Path): The path to the table file.

        Returns:
            TableBuilder: The table builder instance.
        """

        # Set the path of the table builder
        self["path"] = value

        # Return the TableBuilder instance to the caller
        return self


class TableLoader:
    """
    A class for loading a table from a file.
    """

    @classmethod
    def load(
        cls,
        path: Path,
    ) -> Table:
        """
        Load a table from a file.

        Args:
            path (Path): The path to the table file.

        Returns:
            Table: The loaded table.

        Raises:
            Exception: If an error occurs.
        """
        try:
            # Open the file
            data: dict[str, Any] = json.load(FileOpener.open(path=path))

            # Return the Table object to the caller
            return TableFactory.create(**data)
        except Exception as e:
            # Re-raise the exception to the caller
            raise e


# ---- Exports ----

# Auto-export all non-private names
__all__: Final[list[str]] = [name for name in globals() if not name.startswith("_")]
