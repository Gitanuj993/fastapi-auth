-- Creating user table | Manually
CREATE TABLE users(
	id UUID PRIMARY KEY,
	username VARCHAR(50) NOT NULL UNIQUE,
	email VARCHAR(255) NOT NULL UNIQUE,
	hashed_password TEXT NOT NULL,
	is_active BOOLEAN NOT NULL DEFAULT TRUE,
	role VARCHAR(20) NOT NULL DEFAULT 'user',
	created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),

	CONSTRAINT valid_user_role CHECK ( role IN ('user','admin')) 

	);


-- 
select * from users ;