import { useState } from 'react';

const FilterSortForm = ({ onFilterSort }) => {
  const [filter, setFilter] = useState('');
  const [sort, setSort] = useState('');

  const handleFilterChange = (e) => {
    setFilter(e.target.value);
  };

  const handleSortChange = (e) => {
    setSort(e.target.value);
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    onFilterSort({ filter, sort });
  };

  return (
    <form onSubmit={handleSubmit}>
      <input type="text" placeholder="Filter" value={filter} onChange={handleFilterChange} />
      <input type="text" placeholder="Sort by" value={sort} onChange={handleSortChange} />
      <button type="submit">Apply</button>
    </form>
  );
};

export default FilterSortForm;