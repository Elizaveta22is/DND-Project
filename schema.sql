CREATE DATABASE console_quest_21
    ENCODING 'UTF8';

CREATE TABLE IF NOT EXISTS players (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS saves (
    id SERIAL PRIMARY KEY,
    player_id INT NOT NULL REFERENCES players(id) ON DELETE CASCADE,
    character_name VARCHAR(100) NOT NULL,
    hp INT NOT NULL DEFAULT 10,
    mp INT NOT NULL DEFAULT 5,
    luck INT NOT NULL DEFAULT 0,
    current_step INT NOT NULL DEFAULT 1 CHECK (current_step BETWEEN 1 AND 10),
    is_finished BOOLEAN NOT NULL DEFAULT FALSE,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS inventory (
    id SERIAL PRIMARY KEY,
    save_id INT NOT NULL REFERENCES saves(id) ON DELETE CASCADE,
    item_name VARCHAR(100) NOT NULL,
    effect_hp INT NOT NULL DEFAULT 0,
    effect_mp INT NOT NULL DEFAULT 0,
    quantity INT NOT NULL DEFAULT 1 CHECK (quantity >= 0)
);

CREATE TABLE IF NOT EXISTS player_achievements (
    id SERIAL PRIMARY KEY,
    save_id INT NOT NULL REFERENCES saves(id) ON DELETE CASCADE,
    achievement_code VARCHAR(50) NOT NULL,
    title VARCHAR(150) NOT NULL,
    unlocked_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT uq_save_achievement UNIQUE (save_id, achievement_code)
);

CREATE TABLE IF NOT EXISTS step_history (
    id SERIAL PRIMARY KEY,
    save_id INT NOT NULL REFERENCES saves(id) ON DELETE CASCADE,
    step_number INT NOT NULL,
    choice_num INT NOT NULL,
    roll_d21 INT NOT NULL,
    modifier INT NOT NULL,
    total_roll INT NOT NULL,
    outcome VARCHAR(30) NOT NULL,
    hp_delta INT NOT NULL DEFAULT 0,
    mp_delta INT NOT NULL DEFAULT 0
);
