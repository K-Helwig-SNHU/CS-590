-- 2172

select count(v.cn_code)
	from public.nutrient_values v
	join public.nutrient_descriptions d
		on v.nutrient_code = d.nutrient_code
	where d.nutrient_description = 'Protein' 
		and v.nutrient_value > 20;
