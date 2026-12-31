-- IPSD: Time-Windowed Cloud Data Platform (Supabase PostgreSQL)
-- Jalankan di Supabase > SQL Editor. Aman dijalankan ulang.

-- Audit setiap run pipeline
create table if not exists run_audit (
    run_id                 uuid primary key,
    window_start_utc       timestamptz not null,
    window_end_utc         timestamptz not null,   -- eksklusif
    raw_count              integer not null,
    clean_count            integer,
    rejected_count         integer,
    execution_duration_sec double precision,
    status                 text not null check (status in ('RUNNING','SUCCESS','FAILED')),
    created_at             timestamptz not null default now()
);

-- Fact table: satu baris per event
create table if not exists fact_earthquake (
    event_id           text primary key,
    time_utc           timestamptz not null,
    updated_utc        timestamptz,
    magnitude          double precision check (magnitude >= 0),
    place              text,
    longitude          double precision check (longitude between -180 and 180),
    latitude           double precision check (latitude between -90 and 90),
    depth_km           double precision check (depth_km >= 0),
    tsunami            integer check (tsunami in (0,1)),
    alert              text,
    sig                integer,
    event_type         text,
    magnitude_category text check (magnitude_category in ('Minor','Light','Moderate','Strong')),
    depth_category     text check (depth_category in ('Shallow','Intermediate','Deep')),
    date_utc           date,
    hour_utc           smallint check (hour_utc between 0 and 23),
    day_of_week        text,
    region             text,
    run_id             uuid references run_audit(run_id),
    loaded_at          timestamptz not null default now()
);
create index if not exists idx_fact_time   on fact_earthquake (time_utc);
create index if not exists idx_fact_region on fact_earthquake (region);

-- Record yang ditolak quality gate
create table if not exists quarantine_earthquake (
    run_id        uuid references run_audit(run_id),
    event_id      text,
    reject_reason text not null,
    raw_record    jsonb
);

-- Tabel ringkasan
create table if not exists summary_magnitude (
    magnitude_category text primary key,
    event_count        integer not null,
    avg_magnitude      double precision,
    max_magnitude      double precision
);
create table if not exists summary_depth (
    depth_category text primary key,
    event_count    integer not null,
    avg_depth_km   double precision,
    max_magnitude  double precision
);
create table if not exists summary_hourly (
    date_utc      date,
    hour_utc      smallint,
    event_count   integer not null,
    avg_magnitude double precision,
    max_magnitude double precision,
    primary key (date_utc, hour_utc)
);
create table if not exists summary_region (
    region        text primary key,
    event_count   integer not null,
    avg_magnitude double precision,
    max_magnitude double precision,
    tsunami_count integer not null default 0
);

-- Tutup akses lewat API publik Supabase (koneksi postgres tetap bisa)
alter table run_audit             enable row level security;
alter table fact_earthquake       enable row level security;
alter table quarantine_earthquake enable row level security;
alter table summary_magnitude     enable row level security;
alter table summary_depth         enable row level security;
alter table summary_hourly        enable row level security;
alter table summary_region        enable row level security;

-- Cek duplikat (jalankan setelah load dan re-run; harus 0 baris)
select event_id, count(*) from fact_earthquake
group by event_id having count(*) > 1;
