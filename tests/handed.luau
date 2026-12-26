-- What tests/with.sh hands over: the words of the command line, then a name and a source for every file.
return function(sources: string, ...: string): { string }
	local all = { ... }
	for _, text in (require :: any)(sources) :: { string } do
		table.insert(all, text)
	end
	return all
end
