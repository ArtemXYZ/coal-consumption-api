"""
    Модуль содержит запросы к удаленной БД.
"""

# API: Расход угля по Федеральным округам (всем) за указанный месяц:
GET_COAL_CONSUMPTION_BY_FEDERAL_DISTRICT_PER_MONTH = """
    select 
            COALESCE(SUM(coal.daily_fuel_consumption), 0) as expense_coal -- ! Расход топлива за сутки, если None - 0
        ,	rfd.abbreviation
        ,	rfd.district_name_ru
    from 
        objects.tec_objects tob 
    inner join 
        (
            select
                dect.date_in_report
            , 	dect.daily_fuel_consumption -- ! Расход топлива за сутки
            , 	dect.tec_objects_id
            from
                tec.daily_energy_consumption_tec dect 
            where dect.type_fuel = 'уголь'
                AND dect.date_in_report >= MAKE_DATE(:year, :month, 1)
                AND dect.date_in_report < (MAKE_DATE(:year, :month, 1) + INTERVAL '1 month')
        ) as coal
    on tob.id = coal.tec_objects_id 
    inner join 
        -- Регионы
        (
            select 
                g.gai_code
            ,	r.full_region_name_ru
            ,	fd.abbreviation
            ,	fd.district_name_ru
            from
                territory.region_gai_codes g
            inner join 
                territory.regions r 
            on g.region_id = r.id
            inner join 
                territory.federal_districts fd  
            on r.federal_districts_id = fd.id
        ) as rfd
    on tob.region_id_in_geo_db = rfd.gai_code
    group by 
            rfd.abbreviation
        ,	rfd.district_name_ru
"""

# API: Расход угля по федеральным Округам на дату (период):
GET_COAL_CONSUMPTION_BY_FEDERAL_DISTRICT_PER_PERIOD = """
    select 
            COALESCE(SUM(coal.daily_fuel_consumption), 0) as expense_coal -- ! Расход топлива за сутки, если None - 0
        ,	rfd.abbreviation
        ,	rfd.district_name_ru
    from 
        objects.tec_objects tob 
    inner join 
        (
            select
                dect.date_in_report
            , 	dect.daily_fuel_consumption -- ! Расход топлива за сутки
            , 	dect.tec_objects_id
            from
                tec.daily_energy_consumption_tec dect 
            where dect.type_fuel = 'уголь'
                AND dect.date_in_report >= :start
                AND dect.date_in_report <= :end
        ) as coal
    on tob.id = coal.tec_objects_id 
    inner join 
        -- Регионы
        (
            select 
                g.gai_code
            ,	r.full_region_name_ru
            ,	fd.abbreviation
            ,	fd.district_name_ru
            from
                territory.region_gai_codes g
            inner join 
                territory.regions r 
            on g.region_id = r.id
            inner join 
                territory.federal_districts fd  
            on r.federal_districts_id = fd.id
        ) as rfd
    on tob.region_id_in_geo_db = rfd.gai_code
    group by 
            rfd.abbreviation
        ,	rfd.district_name_ru
"""

# API: Расход угля по России на дату (период):
GET_COAL_CONSUMPTION_BY_COUNTRY_PER_PERIOD = """
    select
        sum(dect.daily_fuel_consumption) as expense_coal -- ! Расход топлива за сутки
    from
        tec.daily_energy_consumption_tec dect 
    where dect.type_fuel = 'уголь'
        AND dect.date_in_report >= :start
        AND dect.date_in_report <= :end
"""

# API: Расход угля по России на дату (период):
GET_COAL_CONSUMPTION_BY_COUNTRY_PER_MONTH = """
    select
        sum(dect.daily_fuel_consumption) as expense_coal -- ! Расход топлива за сутки
    from
        tec.daily_energy_consumption_tec dect 
    where dect.type_fuel = 'уголь'
        AND dect.date_in_report >= MAKE_DATE(:year, :month, 1)
        AND dect.date_in_report <= (MAKE_DATE(:year, :month, 1) + INTERVAL '1 month')
"""

# API: Расход угля по России на начало года:
GET_COAL_CONSUMPTION_BY_COUNTRY_PER_BEGIN_YEAR = """
    select
        sum(dect.daily_fuel_consumption) as expense_coal -- ! Расход топлива за сутки
    from
        tec.daily_energy_consumption_tec dect 
    where dect.type_fuel = 'уголь'
        AND dect.date_in_report >= MAKE_DATE(:year, 1, 1)
        AND dect.date_in_report <= (MAKE_DATE(:year, 1, 1) + INTERVAL '1 year')
"""
