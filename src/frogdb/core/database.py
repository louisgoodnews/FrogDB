"""
Author: Louis Goodnews
Date: 2025-10-05
"""

import json
import uuid

from pathlib import Path
from typing import Any, Final, Optional, Self, Union

from frogdb.common.constants import CWD
from frogdb.core.table import Table, TableFactory

from frogdb.utils.files import FileOpener, FileSaver


class Database:
    """
    A class representing a database in the FrogDB library.
    """

    def __init__(
        self,
        identifier: uuid.UUID,
        name: str,
        path: Path,
        data: Optional[dict[str, Any]] = None,
        metadata: Optional[dict[str, Any]] = None,
    ) -> None:
        """
        Initialize a new database instance.

        Args:
            identifier (uuid.UUID): The UUID identifier of the database.
            name (str): The name of the database.
            path (Path): The path to the database file.
            data (Optional[dict[str, Any]], optional): The data dictionary of the database. Defaults to None.
            metadata (Optional[dict[str, Any]], optional): The metadata dictionary of the database. Defaults to None.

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
    def filename(self) -> str:
        """
        Return the filename of the database.

        Returns:
            str: The filename of the database.
        """
        return self._filename

    @property
    def filepath(self) -> Path:
        """
        Return the filepath of the database.

        Returns:
            Path: The filepath of the database.
        """
        return self._filepath

    @property
    def identifier(self) -> uuid.UUID:
        """
        Return the UUID identifier of the database.

        Returns:
            uuid.UUID: The UUID identifier of the database.
        """
        return self._identifier

    @property
    def metadata(self) -> dict[str, Any]:
        """
        Return the metadata dictionary of the database.

        Returns:
            dict[str, Any]: The metadata dictionary of the database.
        """
        return self._metadata

    @property
    def name(self) -> str:
        """
        Return the name of the database.

        Returns:
            str: The name of the database.
        """
        return self._name

    @property
    def path(self) -> Path:
        """
        Return the path to the database file.

        Returns:
            Path: The path to the database file.
        """
        return self._path

    @property
    def total(self) -> int:
        """
        Return the total number of values in the database.

        Returns:
            int: The total number of values in the database.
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
        Set the total number of values in the database.

        Args:
            value (int): The total number of values in the database.

        Returns:
            None
        """
        self._data["total"] = value

    @property
    def values(self) -> list[Table]:
        """
        Return the values list of the database.

        Returns:
            list[Table]: The values list of the database.
        """
        return list(
            self._data.get(
                "values",
                {},
            ).keys()
        )

    def __contains__(
        self,
        value: Table,
    ) -> bool:
        """
        Check if the database contains a value.

        Args:
            value (Table): The value to check for.

        Returns:
            bool: True if the database contains the value, False otherwise.
        """

        # Convert the table to a dictionary
        data: dict[str, Any] = value.to_dict()

        # Remove the data from the data dictionary
        data.pop("data")

        # Remove the definition from the data dictionary
        data.pop("definition")

        # Remove the metadata from the data dictionary
        data.pop("metadata")

        # Iterate over the values in the database
        for value in self._data["values"].values():
            # Check, if the value does not match the data
            if value != data:
                # Continue to the next value
                continue

            # Return True
            return True

        # Return False
        return False

    def __delitem__(
        self,
        key: str,
    ) -> None:
        """
        Delete a key from the database.

        Args:
            key (str): The key to delete.

        Returns:
            None

        Raises:
            ValueError: If the key is not numerical.
            KeyError: If the key is not in the database.
        """

        # Check, if the passed key is not numerical
        if not key.isnumeric():
            # Raise a ValueError exception
            raise ValueError(f"Expected key to be numerical got '{key}' instead")

        # Check, if the passed key is not in the database
        if key not in self._data["values"]:
            # Raise a KeyError exception
            raise KeyError(key)

        # Delete the passed key
        del self._data["values"][key]

    def __eq__(
        self,
        other: "Database",
    ) -> bool:
        """
        Check if the database is equal to another database.

        Args:
            other (Database): The other database to compare to.

        Returns:
            bool: True if the database is equal to the other database, False otherwise.
        """

        # Check if the passed object is an instance of Database
        if not isinstance(
            other,
            Database,
        ):
            # Return False
            return False

        # Return the comparison result
        return self._data == other._data

    def __getitem__(
        self,
        key: str,
    ) -> Optional[Table]:
        """
        Get the value of a key in the database.

        Args:
            key (str): The key to get the value of.

        Returns:
            Optional[Table]: The value of the key, or None if the key does not exist.

        Raises:
            ValueError: If the key is not numerical.
            KeyError: If the key does not exist.
        """

        # Check, if the passed key is not numerical
        if not key.isnumeric():
            # Raise a ValueError exception
            raise ValueError(f"Expected key to be numerical got '{key}' instead")

        # Check, if the passed key is not in the database
        if key not in self._data["values"]:
            # Raise a KeyError exception
            raise KeyError(key)

        # Return the value of the passed key
        return TableFactory.create(**self._data["values"][key])

    def __ge__(
        self,
        other: "Database",
    ) -> bool:
        """
        Check if the database is greater than or equal to another database.

        Args:
            other (Database): The other database to compare to.

        Returns:
            bool: True if the database is greater than or equal to the other database, False otherwise.
        """

        # Check if the passed object is an instance of Database
        if not isinstance(
            other,
            Database,
        ):
            # Return False
            return False

        # Return the comparison result
        return self.total >= other.total

    def __gt__(
        self,
        other: "Database",
    ) -> bool:
        """
        Check if the database is greater than another database.

        Args:
            other (Database): The other database to compare to.

        Returns:
            bool: True if the database is greater than the other database, False otherwise.
        """

        # Check if the passed object is an instance of Database
        if not isinstance(
            other,
            Database,
        ):
            # Return False
            return False

        # Return the comparison result
        return self.total > other.total

    def __le__(
        self,
        other: "Database",
    ) -> bool:
        """
        Check if the database is less than or equal to another database.

        Args:
            other (Database): The other database to compare to.

        Returns:
            bool: True if the database is less than or equal to the other database, False otherwise.
        """

        # Check if the passed object is an instance of Database
        if not isinstance(
            other,
            Database,
        ):
            # Return False
            return False

        # Return the comparison result
        return self.total <= other.total

    def __len__(self) -> int:
        """
        Return the number of values in the database.

        Returns:
            int: The number of values in the database.
        """
        return self.total

    def __lt__(
        self,
        other: "Database",
    ) -> bool:
        """
        Check if the database is less than another database.

        Args:
            other (Database): The other database to compare to.

        Returns:
            bool: True if the database is less than the other database, False otherwise.
        """

        # Check if the passed object is an instance of Database
        if not isinstance(
            other,
            Database,
        ):
            # Return False
            return False

        # Return the comparison result
        return self.total < other.total

    def __repr__(self) -> str:
        """
        Return a string representation of the database.

        Returns:
            str: A string representation of the database.
        """
        return f"<{self.__class__.__name__}(data=[{self.total} {'entry' if self.total == 1 else 'entries'}], identifier={self.identifier}, name={self.name}, path={self.path})>"

    def __setitem__(
        self,
        key: str,
        value: Table,
    ) -> None:
        """
        Set the value of a key in the database.

        Args:
            key (str): The key to set the value of.
            value (Table): The value to set.

        Returns:
            None

        Raises:
            ValueError: If the key is not numerical.
            ValueError: If the value is not an instance of Table.
        """

        # Check, if the passed key is not numerical
        if not key.isnumeric():
            # Raise a ValueError exception
            raise ValueError(f"Expected key to be numerical got '{key}' instead")

        # Check, if the passed value is an instance of Table
        if not isinstance(
            value,
            Table,
        ):
            # Raise a ValueError exception
            raise ValueError(f"Expected value to be an instance of Table got {type(value)} instead")

        # Set the value of the passed key
        self._data["values"][key] = value

    def __str__(self) -> str:
        """
        Return a string representation of the database.

        Returns:
            str: A string representation of the database.
        """
        return self.__repr__()

    def add_metadata(
        self,
        key: str,
        value: Any,
    ) -> None:
        """
        Add metadata to the database.

        Args:
            key (str): The key to add the metadata to.
            value (Any): The value to add.

        Returns:
            None
        """
        self._metadata[key] = value

    def clear(self) -> None:
        """
        Clear the database.

        Returns:
            None
        """
        self._data["values"] = {}
        self.total = 0

    def empty(self) -> bool:
        """
        Check if the database is empty.

        Returns:
            bool: True if the database is empty, False otherwise.
        """
        return self.total == 0

    def get(
        self,
        index: str,
    ) -> Optional[Table]:
        """
        Get data from the database.

        Args:
            index (str): The index of the data to get.

        Returns:
            Optional[Table]: The data, or None if the index does not exist.

        Raises:
            ValueError: If the index is not numerical.
            KeyError: If the index does not exist.
        """

        # Check, if the passed index is not numerical
        if not index.isnumeric():
            # Raise a ValueError exception
            raise ValueError(f"Expected index to be numerical got '{index}' instead")

        # Check, if the passed index is not in the database
        if index not in self._data["values"]:
            # Raise a KeyError exception
            raise KeyError(index)

        # Return the data at the passed index
        return TableFactory.create(**self._data["values"][index])

    def get_metadata(
        self,
        key: str,
    ) -> Optional[Any]:
        """
        Get metadata from the database.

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
    ) -> Optional[Union[Table, Any]]:
        """
        Get data from the database, or a default value if the index does not exist.

        Args:
            index (str): The index of the data to get.
            default (Optional[Any], optional): The default value to return if the index does not exist. Defaults to None.

        Returns:
            Optional[Union[Table, Any]]: The data, or the default value if the index does not exist.

        Raises:
            ValueError: If the index is not numerical.
        """

        # Check, if the passed index is not numerical
        if not index.isnumeric():
            # Raise a ValueError exception
            raise ValueError(f"Expected index to be numerical got '{index}' instead")

        # Check, if the passed index is not in the database
        if index not in self._data["values"]:
            # Return the default value
            return default

        # Return the data at the passed index
        return TableFactory.create(**self._data["values"][index])

    def insert(
        self,
        table: Table,
    ) -> str:
        """
        Insert data into the database.

        Args:
            table (Table): The table to insert.

        Returns:
            str: The identifier of the inserted data.

        Raises:
            ValueError: If the table is not an instance of Table.
        """

        # Check if the passed table is an instance of Table
        if not isinstance(
            table,
            Table,
        ):
            # Raise a ValueError exception
            raise ValueError(f"Expected table to be an instance of Table got {type(table)} instead")

        # Convert the table to a dictionary
        data: dict[str, Any] = table.to_dict()

        # Remove the data from the data dictionary
        data.pop("data")

        # Remove the definition from the data dictionary
        data.pop("definition")

        # Remove the metadata from the data dictionary
        data.pop("metadata")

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
        Load the database from the file.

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
            # Load the database from the file
            data: dict[str, Any] = json.loads(FileOpener.open(path=self.filepath))

            # Set the data of the database
            self._data = data["data"]
        except Exception as e:
            # Re-raise the exception to the caller
            raise e

    def pop(
        self,
        index: str,
    ) -> Optional[Table]:
        """
        Pop data from the database.

        Args:
            index (str): The index of the data to pop.

        Returns:
            Optional[Table]: The data, or None if the index does not exist.

        Raises:
            ValueError: If the index is not numerical.
            KeyError: If the index does not exist.
        """

        # Check, if the passed index is not numerical
        if not index.isnumeric():
            # Raise a ValueError exception
            raise ValueError(f"Expected index to be numerical got '{index}' instead")

        # Check, if the passed index is not in the database
        if index not in self._data["values"]:
            # Raise a KeyError exception
            raise KeyError(index)

        # Pop the data
        value: dict[str, Any] = self._data["values"].pop(index)

        # Check if the value is None
        if value is not None:
            # Convert the value to a table
            value = TableFactory.create(**value)

        # Decrement the total
        self.total -= 1

        # Return the value
        return value

    def pop_or_default(
        self,
        index: str,
        default: Optional[Any] = None,
    ) -> Optional[Union[Table, Any]]:
        """
        Pop data from the database, or a default value if the index does not exist.

        Args:
            index (str): The index of the data to pop.
            default (Optional[Any], optional): The default value to return if the index does not exist. Defaults to None.

        Returns:
            Optional[Union[Table, Any]]: The data, or the default value if the index does not exist.

        Raises:
            ValueError: If the index is not numerical.
        """

        # Check, if the passed index is not numerical
        if not index.isnumeric():
            # Return the default value
            return default

        # Check, if the passed index is not in the database
        if index not in self._data["values"]:
            # Return the default value
            return default

        # Pop the data
        value: Optional[Any] = self._data["values"].pop(
            index,
            None,
        )

        # Check if the value is not None
        if value is not None:
            # Convert the value to a table
            value = TableFactory.create(**value)

        # Decrement the total
        self.total -= 1

        # Return the value
        return value

    def remove(
        self,
        index: str,
    ) -> None:
        """
        Remove data from the database.

        Args:
            index (str): The index of the data to remove.

        Returns:
            None

        Raises:
            ValueError: If the index is not numerical.
            KeyError: If the index does not exist.
        """

        # Check, if the passed index is not numerical
        if not index.isnumeric():
            # Raise a ValueError exception
            raise ValueError(f"Expected index to be numerical got '{index}' instead")

        # Check, if the passed index is not in the database
        if index not in self._data["values"]:
            # Raise a KeyError exception
            raise KeyError(index)

        # Remove the data
        del self._data["values"][index]

        # Decrement the total
        self.total -= 1

    def remove_metadata(
        self,
        key: str,
    ) -> None:
        """
        Remove metadata from the database.

        Args:
            key (str): The key to remove the metadata from.

        Returns:
            None
        """
        del self._metadata[key]

    def save(self) -> None:
        """
        Save the database to a file.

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
        Convert the database to a dictionary.

        Returns:
            dict[str, Any]: The database as a dictionary.
        """

        return {
            "data": self._data,
            "identifier": str(self.identifier),
            "metadata": self._metadata,
            "name": self.name,
            "path": str(self.path),
        }

    def to_json(self) -> str:
        """
        Convert the database to a JSON string.

        Returns:
            str: The database as a JSON string.
        """
        return json.dumps(
            obj=self.to_dict(),
            indent=4,
        )

    def update(
        self,
        index: str,
        table: Table,
    ) -> None:
        """
        Update data in the database.

        Args:
            index (str): The index of the data to update.
            table (Table): The table to update.

        Returns:
            None

        Raises:
            ValueError: If the index is not numerical.
            KeyError: If the index does not exist.
        """

        # Check, if the passed index is not numerical
        if not index.isnumeric():
            # Raise a ValueError exception
            raise ValueError(f"Expected index to be numerical got '{index}' instead")

        # Check, if the passed index is not in the database
        if index not in self._data["values"]:
            # Raise a KeyError exception
            raise KeyError(index)

        # Convert the table to a dictionary
        data: dict[str, Any] = table.to_dict()

        # Remove the data from the data dictionary
        data.pop("data")

        # Remove the definition from the data dictionary
        data.pop("definition")

        # Remove the metadata from the data dictionary
        data.pop("metadata")

        # Update the data
        self._data["values"][index].update(**data)


class DatabaseFactory:
    """
    A factory class for creating database instances.
    """

    @classmethod
    def create(
        cls,
        name: str,
        data: Optional[dict[str, Any]] = None,
        metadata: Optional[dict[str, Any]] = None,
        path: Optional[Path] = None,
    ) -> Database:
        """
        Create a new database instance.

        Args:
            data (Optional[dict[str, Any]], optional): The data dictionary of the database. Defaults to None.
            metadata (Optional[dict[str, Any]], optional): The metadata dictionary of the database. Defaults to None.
            name (str): The name of the database.
            path (Optional[Path], optional): The path to the database file. Defaults to None.

        Returns:
            Database: The created database instance.
        """

        # Generate a UUID identifier
        identifier: uuid.UUID = uuid.uuid4()

        # Check if the path is None
        if path is None:
            # Set the path to the current working directory
            path = CWD

        # Return the created database instance
        return Database(
            data=data,
            identifier=identifier,
            metadata=metadata,
            name=name,
            path=path,
        )

    @classmethod
    def create_default(
        cls,
        name: str,
    ) -> Database:
        """
        Create a default database instance.

        Args:
            name (str): The name of the database.

        Returns:
            Database: The created database instance.
        """

        # Return the created database instance
        return cls.create(name=name)


class DatabaseBuilder:
    """
    A builder class for creating database instances.
    """

    def __init__(self) -> None:
        """
        Initialize the DatabaseBuilder instance.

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
        other: "DatabaseBuilder",
    ) -> bool:
        """
        Check if the database builder is equal to another database builder.

        Args:
            other (DatabaseBuilder): The other database builder to compare to.

        Returns:
            bool: True if the database builder is equal to the other database builder, False otherwise.
        """

        # Check if the passed object is an instance of DatabaseBuilder
        if not isinstance(
            other,
            DatabaseBuilder,
        ):
            # Return False
            return False

        # Return the comparison result
        return self._configuration == other._configuration

    def __ge__(
        self,
        other: "DatabaseBuilder",
    ) -> bool:
        """
        Check if the database builder is greater than or equal to another database builder.

        Args:
            other (DatabaseBuilder): The other database builder to compare to.

        Returns:
            bool: True if the database builder is greater than or equal to the other database builder, False otherwise.
        """

        # Check if the passed object is an instance of DatabaseBuilder
        if not isinstance(
            other,
            DatabaseBuilder,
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
        other: "DatabaseBuilder",
    ) -> bool:
        """
        Check if the database builder is greater than another database builder.

        Args:
            other (DatabaseBuilder): The other database builder to compare to.

        Returns:
            bool: True if the database builder is greater than the other database builder, False otherwise.
        """

        # Check if the passed object is an instance of DatabaseBuilder
        if not isinstance(
            other,
            DatabaseBuilder,
        ):
            # Return False
            return False

        # Return the comparison result
        return self._configuration > other._configuration

    def __le__(
        self,
        other: "DatabaseBuilder",
    ) -> bool:
        """
        Check if the database builder is less than or equal to another database builder.

        Args:
            other (DatabaseBuilder): The other database builder to compare to.

        Returns:
            bool: True if the database builder is less than or equal to the other database builder, False otherwise.
        """

        # Check if the passed object is an instance of DatabaseBuilder
        if not isinstance(
            other,
            DatabaseBuilder,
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
        other: "DatabaseBuilder",
    ) -> bool:
        """
        Check if the database builder is less than another database builder.

        Args:
            other (DatabaseBuilder): The other database builder to compare to.

        Returns:
            bool: True if the database builder is less than the other database builder, False otherwise.
        """

        # Check if the passed object is an instance of DatabaseBuilder
        if not isinstance(
            other,
            DatabaseBuilder,
        ):
            # Return False
            return False

        # Return the comparison result
        return self._configuration < other._configuration

    def __repr__(self) -> str:
        """
        Return a string representation of the database builder.

        Returns:
            str: A string representation of the database builder.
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
        Return a string representation of the database builder.

        Returns:
            str: A string representation of the database builder.
        """
        return self.__repr__()

    def build(self) -> Database:
        """
        Build the database.

        Returns:
            Database: The built database.
        """

        # Create a new Database object
        database: Database = DatabaseFactory.create(**self._configuration)

        # Clear the configuration dictionary
        self._configuration.clear()

        # Return the Database object to the caller
        return database

    def with_data(
        self,
        value: dict[str, Any],
    ) -> Self:
        """
        Set the data dictionary of the database builder.

        Args:
            value (dict[str, Any]): The data dictionary of the database.

        Returns:
            DatabaseBuilder: The database builder instance.
        """

        # Set the data dictionary of the database builder
        self["data"] = value

        # Return the DatabaseBuilder instance to the caller
        return self

    def with_metadata(
        self,
        value: dict[str, Any],
    ) -> Self:
        """
        Set the metadata dictionary of the database builder.

        Args:
            value (dict[str, Any]): The metadata dictionary of the database.

        Returns:
            DatabaseBuilder: The database builder instance.
        """

        # Set the metadata dictionary of the database builder
        self["metadata"] = value

        # Return the DatabaseBuilder instance to the caller
        return self

    def with_name(
        self,
        value: str,
    ) -> Self:
        """
        Set the name of the database builder.

        Args:
            value (str): The name of the database.

        Returns:
            DatabaseBuilder: The database builder instance.
        """

        # Set the name of the database builder
        self["name"] = value

        # Return the DatabaseBuilder instance to the caller
        return self

    def with_path(
        self,
        value: Path,
    ) -> Self:
        """
        Set the path of the database builder.

        Args:
            value (Path): The path to the database file.

        Returns:
            DatabaseBuilder: The database builder instance.
        """

        # Set the path of the database builder
        self["path"] = value

        # Return the DatabaseBuilder instance to the caller
        return self


class DatabaseLoader:
    """
    A class for loading a database from a file.
    """

    @classmethod
    def load(
        cls,
        path: Path,
    ) -> Database:
        """
        Load a database from a file.

        Args:
            path (Path): The path to the database file.

        Returns:
            Database: The loaded database.

        Raises:
            Exception: If an error occurs.
        """
        try:
            # Open the file
            data: dict[str, Any] = json.load(FileOpener.open(path))

            # Return the Database object to the caller
            return DatabaseFactory.create(**data)
        except Exception as e:
            # Re-raise the exception to the caller
            raise e


# ---- Exports ----

# Auto-export all non-private names
__all__: Final[list[str]] = [name for name in globals() if not name.startswith("_")]
