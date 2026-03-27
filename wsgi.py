from app import app
#import os

if __name__ == "__main__":
  #port = int(os.environ.get("PORT", 80))
  app.config['MYSQL_HOST'] = 'localhost'
  app.config['MYSQL_USER'] = 'root'
  app.config['MYSQL_PORT'] = 3306
  app.config['MYSQL_PASSWORD'] = ''
  app.config['MYSQL_DB'] = 'quizapp'
  app.config['MYSQL_CURSORCLASS'] = 'DictCursor'

  
  app.secret_key = 'fsvsfvxerwDDDfgsfsvsvsd'
  app.config['SESSION_TYPE'] = 'filesystem'
  app.jinja_env.cache = {}
  app.run(debug=True)
