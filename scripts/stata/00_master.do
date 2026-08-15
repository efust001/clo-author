version 18.0
clear all
set more off
set varabbrev off
set seed 20260815

* Run this driver from the repository root.
local project_root "`c(pwd)'"
capture confirm file "`project_root'/AGENTS.md"
if _rc {
    display as error "Start Stata in the repository root before running scripts/stata/00_master.do."
    exit 601
}

capture mkdir "quality_reports/logs"
capture log close _all
log using "quality_reports/logs/stata_master.smcl", replace name(master)

display as text "Project root: `project_root'"
display as text "Stata version: `c(stata_version)'"
display as text "Run date: `c(current_date)' `c(current_time)'"

* Recommended modular sequence. Uncomment files after creating them.
* do "scripts/stata/10_prepare.do"
* do "scripts/stata/20_variables.do"
* do "scripts/stata/30_analysis.do"
* do "scripts/stata/40_tables.do"

* Minimum checks expected in component programs:
*   isid <identifier date>
*   count if missing(<required variables>)
*   assert <range or accounting identity>
*   tab _merge after each merge, before dropping _merge
*   report observations and unique firms after material restrictions

log close master
