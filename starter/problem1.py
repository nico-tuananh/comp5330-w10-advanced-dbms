"""Problem 1: create a small, partitioned Iceberg table in a local catalog."""
from pathlib import Path

import duckdb
import pyarrow as pa
from pyiceberg.catalog import load_catalog
from pyiceberg.partitioning import PartitionField, PartitionSpec
from pyiceberg.schema import Schema
from pyiceberg.transforms import IdentityTransform
from pyiceberg.types import LongType, NestedField, StringType

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / '.lab_data'


def initialize():
    DATA.mkdir(exist_ok=True)
    catalog = load_catalog('lab', type='sql', uri=f'sqlite:///{DATA / "catalog.db"}', warehouse=str(DATA / 'warehouse'))
    catalog.create_namespace_if_not_exists('market')
    schema = Schema(NestedField(1, 'order_id', LongType()), NestedField(2, 'province', StringType()), NestedField(3, 'amount', LongType()))
    spec = PartitionSpec(PartitionField(source_id=2, field_id=1000, transform=IdentityTransform(), name='province'))
    if not catalog.table_exists('market.orders'):
        table = catalog.create_table('market.orders', schema=schema, partition_spec=spec)
        table.append(pa.table({'order_id': pa.array([1, 2, 3, 4, 5, 6], type=pa.int64()), 'province': ['Ha Noi', 'Ha Noi', 'Ha Noi', 'Ha Noi', 'Hue', 'Da Nang'], 'amount': pa.array([10, 20, 30, 40, 50, 60], type=pa.int64())}))
    return catalog.load_table('market.orders')


def province_totals(arrow_table):
    raise NotImplementedError("Complete this function using the handout")


if __name__ == '__main__':
    table = initialize()
    print('Iceberg metadata:', table.metadata_location)
    print('Partition spec:', table.spec())
    print('Totals:', province_totals(table.scan().to_arrow()))
