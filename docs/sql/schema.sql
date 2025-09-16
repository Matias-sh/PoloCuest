-- PoloCuest Database Schema
-- PostgreSQL 15+

-- Users table - extends Django's auth_user
CREATE TABLE IF NOT EXISTS quiz_user (
    id SERIAL PRIMARY KEY,
    password VARCHAR(128) NOT NULL,
    last_login TIMESTAMP WITH TIME ZONE,
    is_superuser BOOLEAN NOT NULL,
    username VARCHAR(150) NOT NULL UNIQUE,
    first_name VARCHAR(150) NOT NULL,
    last_name VARCHAR(150) NOT NULL,
    email VARCHAR(254) NOT NULL UNIQUE,
    is_staff BOOLEAN NOT NULL,
    is_active BOOLEAN NOT NULL,
    date_joined TIMESTAMP WITH TIME ZONE NOT NULL,
    google_sub VARCHAR(255) UNIQUE NOT NULL,
    display_name VARCHAR(255),
    photo_url TEXT,
    total_points INTEGER NOT NULL DEFAULT 0,
    created_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- Sectors of the Scientific and Technological Pole
CREATE TABLE IF NOT EXISTS quiz_sector (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    description TEXT,
    slug VARCHAR(100) UNIQUE NOT NULL,
    "order" INTEGER DEFAULT 0,
    image_url TEXT,
    is_active BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- Quizzes (one per sector)
CREATE TABLE IF NOT EXISTS quiz_quiz (
    id SERIAL PRIMARY KEY,
    sector_id INTEGER NOT NULL REFERENCES quiz_sector(id) ON DELETE CASCADE,
    title VARCHAR(255) NOT NULL,
    time_limit_seconds INTEGER NOT NULL DEFAULT 300,
    is_active BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- Questions (single or multiple choice)
CREATE TABLE IF NOT EXISTS quiz_question (
    id SERIAL PRIMARY KEY,
    quiz_id INTEGER NOT NULL REFERENCES quiz_quiz(id) ON DELETE CASCADE,
    text TEXT NOT NULL,
    type VARCHAR(10) NOT NULL CHECK (type IN ('single', 'multiple')),
    "order" INTEGER NOT NULL DEFAULT 0
);

-- Answer choices for questions
CREATE TABLE IF NOT EXISTS quiz_choice (
    id SERIAL PRIMARY KEY,
    question_id INTEGER NOT NULL REFERENCES quiz_question(id) ON DELETE CASCADE,
    text VARCHAR(500) NOT NULL,
    is_correct BOOLEAN NOT NULL DEFAULT false,
    "order" INTEGER NOT NULL DEFAULT 0
);

-- User quiz attempts
CREATE TABLE IF NOT EXISTS quiz_attempt (
    id SERIAL PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES quiz_user(id) ON DELETE CASCADE,
    quiz_id INTEGER NOT NULL REFERENCES quiz_quiz(id) ON DELETE CASCADE,
    sector_id INTEGER NOT NULL REFERENCES quiz_sector(id) ON DELETE CASCADE,
    started_at TIMESTAMP WITH TIME ZONE NOT NULL,
    finished_at TIMESTAMP WITH TIME ZONE,
    elapsed_seconds INTEGER,
    score INTEGER,
    answers_json JSONB,
    created_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(user_id, sector_id) -- One attempt per user per sector
);

-- Indexes for performance
CREATE INDEX IF NOT EXISTS idx_quiz_user_google_sub ON quiz_user(google_sub);
CREATE INDEX IF NOT EXISTS idx_quiz_user_total_points ON quiz_user(total_points DESC);
CREATE INDEX IF NOT EXISTS idx_quiz_sector_slug ON quiz_sector(slug);
CREATE INDEX IF NOT EXISTS idx_quiz_sector_active ON quiz_sector(is_active, "order");
CREATE INDEX IF NOT EXISTS idx_quiz_quiz_sector ON quiz_quiz(sector_id, is_active);
CREATE INDEX IF NOT EXISTS idx_quiz_question_quiz ON quiz_question(quiz_id, "order");
CREATE INDEX IF NOT EXISTS idx_quiz_choice_question ON quiz_choice(question_id, "order");
CREATE INDEX IF NOT EXISTS idx_quiz_attempt_user_sector ON quiz_attempt(user_id, sector_id);
CREATE INDEX IF NOT EXISTS idx_quiz_attempt_score ON quiz_attempt(score DESC);
CREATE INDEX IF NOT EXISTS idx_quiz_attempt_sector_score ON quiz_attempt(sector_id, score DESC);

-- Insert sample data for development
INSERT INTO quiz_sector (name, description, slug, "order", image_url) VALUES
('Biotecnología', 'Sector dedicado a la investigación y desarrollo en biotecnología', 'biotecnologia', 1, 'https://polocuest.app/images/biotecnologia.jpg'),
('Tecnología de la Información', 'Centro de desarrollo de software y tecnologías digitales', 'tecnologia-informacion', 2, 'https://polocuest.app/images/tecnologia.jpg'),
('Energías Renovables', 'Investigación en energía solar, eólica y sustentable', 'energias-renovables', 3, 'https://polocuest.app/images/energia.jpg'),
('Agrotecnología', 'Innovación en técnicas agrícolas y ganaderas', 'agrotecnologia', 4, 'https://polocuest.app/images/agro.jpg'),
('Nanotecnología', 'Desarrollo de materiales y dispositivos a escala nanométrica', 'nanotecnologia', 5, 'https://polocuest.app/images/nano.jpg')
ON CONFLICT (slug) DO NOTHING;

-- Functions for automatic timestamp updates
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = CURRENT_TIMESTAMP;
    RETURN NEW;
END;
$$ language 'plpgsql';

-- Trigger for automatic updated_at on users
CREATE TRIGGER update_quiz_user_updated_at BEFORE UPDATE ON quiz_user
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

-- Views for common queries
CREATE OR REPLACE VIEW leaderboard_global AS
SELECT
    ROW_NUMBER() OVER (ORDER BY total_points DESC, created_at ASC) as rank,
    id,
    display_name,
    email,
    photo_url,
    total_points as score,
    (SELECT COUNT(DISTINCT sector_id) FROM quiz_attempt WHERE user_id = quiz_user.id) as sectors_completed
FROM quiz_user
WHERE total_points > 0
ORDER BY total_points DESC, created_at ASC;

CREATE OR REPLACE VIEW leaderboard_by_sector AS
SELECT
    ROW_NUMBER() OVER (PARTITION BY sector_id ORDER BY score DESC, created_at ASC) as rank,
    a.sector_id,
    s.name as sector_name,
    u.id as user_id,
    u.display_name,
    u.email,
    u.photo_url,
    a.score
FROM quiz_attempt a
JOIN quiz_user u ON a.user_id = u.id
JOIN quiz_sector s ON a.sector_id = s.id
ORDER BY sector_id, score DESC, a.created_at ASC;