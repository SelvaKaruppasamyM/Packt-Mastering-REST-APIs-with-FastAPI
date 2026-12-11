import databases
import sqlalchemy
from config import config

metadata = sqlalchemy.MetaData() #central container object that holds structural definitions of a database—such as Table objects, columns, data types, primary keys, foreign keys, indexes, and constraints—in Python memory.

post_table= sqlalchemy.Table(
    "posts", #Name of the Table
    metadata, 
    sqlalchemy.Column('id',sqlalchemy.Integer, primary_key=True),
    sqlalchemy.Column('body', sqlalchemy.String)
)

comment_table =sqlalchemy.Table(
    "comments",
    metadata,
    sqlalchemy.Column('id',sqlalchemy.Integar, primary_key=True),
    sqlalchemy.Column('body', sqlalchemy.String),
    sqlalchemy.Column('post_id', sqlalchemy.ForeignKey('posts.id'), nullable= False)
)



engine = sqlalchemy.create_engine(
    config.DATABASE_URl, connect_args={"check_same_thread": False}
) #establishes a connection to the database and provides a source of database connectivity and behavior

metadata.create_all(engine) # Create all tables in the metadata

database= databases.Database(
    config.DATABASE_URL, force_rollback=config.DB_FORCE_ROLLBACK
) # creates the database object to interact with database
