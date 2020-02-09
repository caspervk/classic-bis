local LibExtraTip = LibStub("LibExtraTip-1")

MediBiS = LibStub("AceAddon-3.0"):NewAddon("MediBiS")
MediBiS.title = GetAddOnMetadata("MediBiS", "Title")
MediBiS.version = GetAddOnMetadata("MediBiS", "Version")
MediBiS.author = GetAddOnMetadata("MediBiS", "Author")
MediBiS.Items = {}
print(("Loaded %s v%s by %s."):format(MediBiS.title, MediBiS.version, MediBiS.author))

local addonName, addonTable = ...

function MediBiS:BISitem(id, class, spec, comment)
	if not MediBiS.Items[id] then
		MediBiS.Items[id] = {}
	end
	table.insert(MediBiS.Items[id], {
		class = class,
		spec = spec,
		comment = comment
	})
end

local function buildExtraTip(tooltip, entries)
	local r, g, b = .9, .8, .5
	LibExtraTip:AddLine(tooltip, " ", r, g, b, true)
	LibExtraTip:AddLine(tooltip, "# Mediocre BiS:", r, g, b, true)
	for k, entry in pairs(entries) do
	    if entry.spec == "Priority:" then
	        local color = {r=r, g=0, b=0}  -- red text for the priority
        else
            local color = RAID_CLASS_COLORS[entry.class:upper()]
        end
   		LibExtraTip:AddDoubleLine(
		    tooltip,
		    entry.spec .. (entry.spec == "" and "" or " ") .. entry.class,
		    entry.comment,
		    color.r, color.g, color.b, color.r, color.g, color.b, true
		)
	end
	LibExtraTip:AddLine(tooltip, " ", r, g, b, true)
end

local function onTooltipSetItem(tooltip, itemLink, quantity)
	if not itemLink then return end

	local itemString = string.match(itemLink, "item[%-?%d:]+")
	local itemId = ({ string.split(":", itemString) })[2]
	if MediBiS.Items[itemId] then
		buildExtraTip(tooltip, MediBiS.Items[itemId])
	end
end

local eventframe = CreateFrame("FRAME", addonName .. "Events")
eventframe:RegisterEvent("PLAYER_ENTERING_WORLD")
local function onEvent(self, event, arg)
	eventframe:UnregisterEvent("PLAYER_ENTERING_WORLD")
	LibExtraTip:AddCallback({ type = "item", callback = onTooltipSetItem, allevents = true })
	LibExtraTip:RegisterTooltip(GameTooltip)
	LibExtraTip:RegisterTooltip(ItemRefTooltip)
end
eventframe:SetScript("OnEvent", onEvent)
