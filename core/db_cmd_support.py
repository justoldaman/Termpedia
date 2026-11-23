# this is a sypport file for the db_cmd.py to get frequently used code sneepets
import sqlite3 as sq

class support:
	def __init__(self, db_path: str):
		self.db_path = db_path

	def cur(self):
		with sq.connect(self.db_path) as conn:
			cursor = conn.cursor()

			return cursor

	def exe(self, query: str):
		self.cur().execute(query)
			
