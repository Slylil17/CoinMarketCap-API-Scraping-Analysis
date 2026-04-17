--VIEW ALL DATA (100 LIMIT)-- 
select * from crypto_data limit 100;


--CHANGED THE "date_added" COLUMN TO "date"--
alter table crypto_data alter column date_added type date;


--CREATING A VIEW FOR THE LATEST DATA + (Capped vs Uncapped Coins)--
create or replace view latest_data as
select *,
	case
		when max_supply is null then 'Inflationary (No Cap)'
		else 'Deflationary (Capped)'
	end as coin_type
from crypto_data
where timestamp = (select max(timestamp) from crypto_data);
	


--LATEST DATA SNAPSHOT--
select * from latest_data;


--TOTAL VS MAX SUPPLY IN THE WORLD--
select name, market_cap
from latest_data
order by market_cap desc;

--DELETING OLD DATA--
delete FROM crypto_data
WHERE timestamp != (SELECT MAX(timestamp) from crypto_data);


--TEST--
select symbol, total_supply, max_supply, timestamp
from crypto_data
--where symbol = 'ETC'
where timestamp = (select max(timestamp) from crypto_data)
order by max_supply desc;






--CALCULATE CURRENCY AGE TO DETERMINE ITS POSITION IN MARKET(VERIFICATION)--
select distinct name, date_added, current_date as today, (current_date - date_added)/365 as age
from crypto_data
order by age desc;

--CREATING A VIEW FOR THE LATEST DATA--
create view latest_data as 
select * from crypto_data
where timestamp = (select max(timestamp) from crypto_data);


--QUCIK CHECK TO SEE WHATS DISRUPTING THE VISUALIZATION--TURNS OUT SHIB & PEPE ARE NO LIMIT COINS-- MIGHT EXCLUDE IT FROM DASHBOARD--
select symbol, max_supply, total_supply
from latest_data
where max_supply is not null
order by total_supply desc;


